from __future__ import annotations

import json
import math
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings


class EmbeddingUnavailableError(Exception):
    """Raised when the configured embedding provider cannot return vectors."""


def _normalize(vector: list[float]) -> list[float]:
    magnitude = math.sqrt(sum(value * value for value in vector))
    if magnitude == 0:
        raise EmbeddingUnavailableError("Embedding provider returned a zero vector")
    return [value / magnitude for value in vector]


def _embed_with_gemini(texts: list[str], task_type: str) -> list[list[float]]:
    api_key = settings.GEMINI_API_KEY
    if not api_key:
        raise EmbeddingUnavailableError("GEMINI_API_KEY is not configured")

    model_name = settings.GEMINI_EMBEDDING_MODEL
    endpoint = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model_name}:embedContent"
    )
    vectors: list[list[float]] = []

    for text in texts:
        payload = {
            "content": {"parts": [{"text": text}]},
            "taskType": task_type,
            "outputDimensionality": settings.GEMINI_EMBEDDING_DIMENSIONS,
        }
        request = Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=settings.GEMINI_TIMEOUT_SECONDS) as response:
                result = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise EmbeddingUnavailableError("Gemini embedding request failed") from exc

        values = result.get("embedding", {}).get("values", [])
        if len(values) != settings.GEMINI_EMBEDDING_DIMENSIONS:
            raise EmbeddingUnavailableError("Gemini returned an unexpected vector size")
        vectors.append(_normalize(values))

    return vectors


def embed_texts(
    texts: list[str],
    *,
    task_type: str = "RETRIEVAL_DOCUMENT",
) -> list[list[float]]:
    """Embed text through Gemini so the deployed web service loads no ML model."""
    cleaned_texts = [text.strip() for text in texts if text and text.strip()]
    if not cleaned_texts:
        return []

    return _embed_with_gemini(cleaned_texts, task_type)


def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    """Compare normalized vectors; return 0 for incompatible/empty vectors."""
    if not vector_a or len(vector_a) != len(vector_b):
        return 0.0

    return sum(a * b for a, b in zip(vector_a, vector_b))
