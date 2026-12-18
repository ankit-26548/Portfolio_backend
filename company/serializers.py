from rest_framework import serializers

from technologies.serializers import TechnologySerializer

from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Company
        fields = (
            "id",
            "name",
            "address",
            "logo",
            "designation",
            "employment_type",
            "location",
            "website",
            "description",
            "start_date",
            "end_date",
            "technologies",
        )
        read_only_fields = ("id", "logo")
