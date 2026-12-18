from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("company", "0002_technology"),
        ("technologies", "0001_initial"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            # rollback: restore the Technology model state; its table remains in technologies app.
            state_operations=[migrations.DeleteModel(name="Technology")],
        ),
        migrations.AddField(  # ok: blank many-to-many adds an empty join table, no default is needed.
            model_name="company",
            name="technologies",
            # ok: blank many-to-many relations need no default for existing Company rows.
            field=models.ManyToManyField(
                blank=True, related_name="companies", to="technologies.technology"
            ),
        ),
    ]
