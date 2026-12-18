from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.throttling import ScopedRateThrottle

from .serializers import EnquirySerializer
from .services import send_enquiry_notification


class EnquiryCreateAPIView(CreateAPIView):
    serializer_class = EnquirySerializer
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "enquiry"

    def perform_create(self, serializer):
        enquiry = serializer.save()
        send_enquiry_notification(enquiry)
