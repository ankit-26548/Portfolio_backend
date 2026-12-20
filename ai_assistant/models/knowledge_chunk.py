from django.db import models
from pgvector.django import VectorField

from common.models import BaseModel


class KnowledgeChunk(BaseModel):
    chunk_key = models.CharField(max_length=150, unique=True)
    text = models.TextField()
    topic = models.CharField(max_length=100)
    visibility = models.CharField(max_length=20, default="restricted")
    source = models.CharField(max_length=255)
    embedding = VectorField(dimensions=384)

    def __str__(self):
        return self.chunk_key
