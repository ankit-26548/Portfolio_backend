from __future__ import annotations

import re
from typing import Any


Chunk = dict[str, Any]


def filter_public_chunks(chunks: list[Chunk]) -> list[Chunk]:
    """Keep only chunks explicitly marked public; missing metadata is rejected."""
    public_chunks = []
    for chunk in chunks:
        metadata = chunk.get("metadata")
        if not isinstance(metadata, dict):
            continue

        visibility = str(metadata.get("visibility", "")).strip().lower()
        if visibility == "public":
            public_chunks.append(chunk)

    return public_chunks


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9_]+", text.lower()))


def score_chunks(query: str, chunks: list[Chunk], top_k: int = 3) -> list[Chunk]:
    """Rank already-approved chunks by simple keyword overlap."""
    if top_k <= 0:
        return []

    query_tokens = _tokenize(query)
    if not query_tokens:
        return []

    ranked: list[tuple[float, Chunk]] = []
    for chunk in chunks:
        text_tokens = _tokenize(str(chunk.get("text", "")))
        overlap = len(query_tokens & text_tokens)
        if overlap:
            ranked.append((overlap / len(query_tokens), chunk))

    ranked.sort(key=lambda item: item[0], reverse=True)
    return [chunk for _, chunk in ranked[:top_k]]


def retrieve_public_chunks(
    query: str,
    chunks: list[Chunk],
    *,
    top_k: int = 3,
) -> list[Chunk]:
    """Apply the public visibility boundary before ranking candidate chunks."""
    allowed_chunks = filter_public_chunks(chunks)
    return score_chunks(query, allowed_chunks, top_k=top_k)


def rank_public_chunks_semantically(
    query: str,
    chunks: list[Chunk],
    *,
    top_k: int = 3,
    min_score: float | None = None,
) -> list[dict[str, Any]]:
    """Rank public chunks and keep only results above the configured score gate."""
    if top_k <= 0:
        return []

    allowed_chunks = filter_public_chunks(chunks)
    if not allowed_chunks:
        return []

    from django.conf import settings  # ok: settings are only needed when semantic search runs

    from .embeddings import cosine_similarity, embed_texts  # ok: provider is loaded on demand

    score_threshold = settings.RAG_MIN_SIMILARITY if min_score is None else min_score

    query_vectors = embed_texts([query], task_type="RETRIEVAL_QUERY")
    document_vectors = embed_texts(
        [str(chunk.get("text", "")) for chunk in allowed_chunks],
        task_type="RETRIEVAL_DOCUMENT",
    )
    if not query_vectors or len(document_vectors) != len(allowed_chunks):
        return []

    query_vector = query_vectors[0]
    scored_chunks = [
        {
            "score": cosine_similarity(query_vector, chunk_vector),
            "chunk": chunk,
        }
        for chunk, chunk_vector in zip(allowed_chunks, document_vectors)
    ]
    scored_chunks.sort(key=lambda item: item["score"], reverse=True)
    return [
        result for result in scored_chunks if result["score"] >= score_threshold
    ][:top_k]


def search_public_knowledge(
    query: str,
    *,
    top_k: int = 3,
    min_score: float | None = None,
) -> list[dict[str, Any]]:
    """Search stored public knowledge vectors in PostgreSQL with pgvector."""
    if not query.strip() or top_k <= 0:
        return []

    from django.conf import settings  # ok: settings are only needed when DB search runs
    from pgvector.django import CosineDistance  # ok: pgvector is only needed for DB search

    from ai_assistant.models import KnowledgeChunk  # ok: load Django model only for DB search
    from .embeddings import embed_texts  # ok: provider is loaded on demand

    query_vectors = embed_texts([query], task_type="RETRIEVAL_QUERY")
    if not query_vectors:
        return []

    score_threshold = settings.RAG_MIN_SIMILARITY if min_score is None else min_score
    maximum_distance = 1.0 - score_threshold
    matches = (
        KnowledgeChunk.objects.filter(is_active=True, visibility="public")
        .annotate(distance=CosineDistance("embedding", query_vectors[0]))
        .filter(distance__lte=maximum_distance)
        .order_by("distance")[:top_k]
    )

    return [
        {
            "score": 1.0 - match.distance,
            "chunk": {
                "id": match.chunk_key,
                "text": match.text,
                "metadata": {
                    "topic": match.topic,
                    "visibility": match.visibility,
                    "source": match.source,
                },
            },
        }
        for match in matches
    ]
