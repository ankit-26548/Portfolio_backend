from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("enquiries", "0001_initial"),
    ]

    operations = [
        # rollback: Django reverses this field alteration to the original unrestricted CharField.
        migrations.AlterField(
            model_name="enquiry",
            name="project_type",
            field=models.CharField(
                choices=[
                    ("Website or web app", "Website or web app"),
                    ("API or backend", "API or backend"),
                    ("Product engineering", "Product engineering"),
                    ("Something else", "Something else"),
                ],
                max_length=100,
            ),
        ),
    ]
