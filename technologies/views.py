from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Technology
from .serializers import TechnologySerializer


class TechnologyViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TechnologySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Technology.objects.filter(is_active=True).order_by("name")
