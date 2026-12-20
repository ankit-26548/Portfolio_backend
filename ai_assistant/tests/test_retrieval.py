import unittest

from ai_assistant.services.retrieval import retrieve_public_chunks


class PublicChunkRetrievalTests(unittest.TestCase):
    def setUp(self):
        self.public_api_chunk = {
            "id": "api_work_001",
            "text": "API experience: Django REST Framework (DRF) ke 100+ API endpoints par kaam kiya.",
            "metadata": {
                "topic": "api_work",
                "visibility": "public",
            },
        }
        self.internal_api_chunk = {
            "id": "api_internal_001",
            "text": "Private API implementation details.",
            "metadata": {
                "topic": "api_work",
                "visibility": "internal",
            },
        }

    def test_api_query_returns_public_chunk(self):
        results = retrieve_public_chunks(
            "DRF endpoints",
            [self.public_api_chunk, self.internal_api_chunk],
        )

        self.assertEqual([chunk["id"] for chunk in results], ["api_work_001"])

    def test_company_query_returns_no_chunk(self):
        results = retrieve_public_chunks(
            "Which company did you work for?",
            [self.public_api_chunk, self.internal_api_chunk],
        )

        self.assertEqual(results, [])

    def test_chunk_without_public_visibility_is_rejected(self):
        chunk_without_visibility = {
            "id": "unknown_visibility",
            "text": "Django REST Framework API endpoints.",
            "metadata": {"topic": "api_work"},
        }

        results = retrieve_public_chunks(
            "DRF endpoints",
            [chunk_without_visibility],
        )

        self.assertEqual(results, [])
