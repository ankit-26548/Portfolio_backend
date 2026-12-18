from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CompanyViewSet
from technologies.views import TechnologyViewSet


router = DefaultRouter()
router.register("companies", CompanyViewSet, basename="company")
router.register("technologies", TechnologyViewSet, basename="technology")

urlpatterns = [
    path("", include(router.urls)),
]
