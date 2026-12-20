from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from django.db import transaction


Chunk = dict[str, Any]
DEFAULT_PROFILE_PATH = (
    Path(__file__).resolve().parents[1] / "knowledge" / "public_api_profile.md"
)


def load_public_profile_chunks(source_path: Path = DEFAULT_PROFILE_PATH) -> list[Chunk]:
    """Load approved public profile text and make one chunk per paragraph."""
    content = source_path.read_text(encoding="utf-8")

    paragraphs: list[tuple[str, str]] = []
    current_lines: list[str] = []
    current_topic = "public_profile"

    def save_paragraph() -> None:
        if current_lines:
            paragraphs.append((" ".join(current_lines), current_topic))
            current_lines.clear()

    for line in content.splitlines():
        stripped_line = line.strip()
        if not stripped_line:
            save_paragraph()
            continue

        if stripped_line.startswith("#"):
            save_paragraph()
            heading = stripped_line.lstrip("# ").strip().lower()
            current_topic = re.sub(r"[^a-z0-9]+", "_", heading).strip("_") or "public_profile"
            continue

        current_lines.append(stripped_line)

    save_paragraph()

    source_name = source_path.name
    return [
        {
            "id": f"public_api_profile_{index:03d}",
            "text": paragraph,
            "metadata": {
                "topic": topic,
                "visibility": "public",
                "source": source_name,
            },
        }
        for index, (paragraph, topic) in enumerate(paragraphs, start=1)
    ]


def index_public_profile_chunks(source_path: Path = DEFAULT_PROFILE_PATH) -> int:
    """Embed approved profile chunks and upsert them into PostgreSQL/pgvector."""
    from ai_assistant.models import KnowledgeChunk  # ok: load Django model only when indexing
    from ai_assistant.services.embeddings import embed_texts  # ok: keep provider lazy
    from ai_assistant.services.retrieval import filter_public_chunks  # ok: avoid import cycle

    chunks = filter_public_chunks(load_public_profile_chunks(source_path))
    vectors = embed_texts([chunk["text"] for chunk in chunks])
    if len(vectors) != len(chunks):
        raise RuntimeError("Could not create an embedding for every public chunk")

    source_name = source_path.name
    active_chunk_keys = []
    with transaction.atomic():
        for chunk, vector in zip(chunks, vectors):
            metadata = chunk["metadata"]
            chunk_key = chunk["id"]
            active_chunk_keys.append(chunk_key)
            KnowledgeChunk.objects.update_or_create(
                chunk_key=chunk_key,
                defaults={
                    "text": chunk["text"],
                    "topic": metadata["topic"],
                    "visibility": "public",
                    "source": metadata["source"],
                    "embedding": vector,
                    "is_active": True,
                },
            )

        KnowledgeChunk.objects.filter(source=source_name).exclude(
            chunk_key__in=active_chunk_keys
        ).update(is_active=False)

    return len(chunks)
