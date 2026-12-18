from rest_framework.permissions import AllowAny
from rest_framework import viewsets

from .models import Company
from .serializers import CompanySerializer


class CompanyViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CompanySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Company.objects.filter(is_active=True).prefetch_related("technologies").order_by("-start_date")

