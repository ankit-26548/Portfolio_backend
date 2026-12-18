import uuid

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("company", "0002_technology"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="ALTER TABLE company_technology RENAME TO technologies_technology",
                    reverse_sql="ALTER TABLE technologies_technology RENAME TO company_technology",
                ),
            ],
            state_operations=[
                migrations.CreateModel(
                    name="Technology",
                    fields=[
                        ("created_at", models.DateTimeField(auto_now_add=True)),
                        ("updated_at", models.DateTimeField(auto_now=True)),
                        ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                        ("is_active", models.BooleanField(db_index=True, default=True)),
                        ("name", models.CharField(max_length=100, unique=True)),
                        ("logo", models.ImageField(blank=True, null=True, upload_to="technologies/logos/")),
                        ("role", models.CharField(blank=True, max_length=255)),
                        ("description", models.TextField(blank=True)),
                        ("color", models.CharField(blank=True, max_length=7)),
                    ],
                    options={
                        "ordering": ("-created_at",),
                        "abstract": False,
                    },
                ),
            ],
        ),
    ]
