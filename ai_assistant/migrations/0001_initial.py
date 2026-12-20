import uuid

from django.db import migrations, models
import pgvector.django


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        pgvector.django.VectorExtension(),
        migrations.CreateModel(
            name="KnowledgeChunk",
            fields=[
                ("created_at", models.DateTimeField(auto_now_add=True, editable=False)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("is_active", models.BooleanField(db_index=True, default=True)),
                ("chunk_key", models.CharField(max_length=150, unique=True)),
                ("text", models.TextField()),
                ("topic", models.CharField(max_length=100)),
                ("visibility", models.CharField(db_index=True, default="restricted", max_length=20)),
                ("source", models.CharField(max_length=255)),
                ("embedding", pgvector.django.vector.VectorField(dimensions=384)),
            ],
            options={
                "ordering": ("-created_at",),
                "abstract": False,
            },
        ),
    ]
