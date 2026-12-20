import logging

from django.db import DatabaseError
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .serializers import AssistantChatRequestSerializer
from .services.embeddings import EmbeddingUnavailableError
from .services.gemini import GeminiUnavailableError, generate_grounded_answer
from .services.retrieval import search_public_knowledge

logger = logging.getLogger(__name__)


class AssistantChatAPIView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "assistant"

    def post(self, request):
        serializer = AssistantChatRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        question = serializer.validated_data["question"]

        try:
            matches = search_public_knowledge(question)
        except (DatabaseError, EmbeddingUnavailableError):
            logger.exception("AI assistant knowledge search failed")
            return Response(
                {"detail": "Assistant knowledge search is temporarily unavailable."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        if not matches:
            return Response(
                {
                    "answer": "I do not have public information to answer that.",
                    "sources": [],
                },
                status=status.HTTP_200_OK,
            )

        context_chunks = [match["chunk"] for match in matches]
        try:
            answer = generate_grounded_answer(question, context_chunks)
        except GeminiUnavailableError:
            logger.exception("AI assistant Gemini request failed")
            return Response(
                {"detail": "Assistant response generation is temporarily unavailable."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        sources = [
            {"id": chunk["id"], "source": chunk["metadata"]["source"]}
            for chunk in context_chunks
        ]
        return Response({"answer": answer, "sources": sources})
