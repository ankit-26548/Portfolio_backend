from django.core.management.base import BaseCommand

from ai_assistant.services.ingestion import index_public_profile_chunks


class Command(BaseCommand):
    help = "Embed and index approved public profile chunks in PostgreSQL/pgvector."

    def handle(self, *args, **options):
        count = index_public_profile_chunks()
        self.stdout.write(
            self.style.SUCCESS(f"Indexed {count} public profile chunk(s).")
        )
