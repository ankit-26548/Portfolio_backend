import logging

from django.conf import settings
from django.core.mail import EmailMessage

logger = logging.getLogger(__name__)


def send_enquiry_notification(enquiry):
    recipient = settings.ENQUIRY_NOTIFICATION_EMAIL
    if not recipient:
        logger.warning("Enquiry notification email is not configured")
        return False

    subject = f"New portfolio enquiry: {enquiry.project_type}"
    message = "\n".join(
        (
            "A new enquiry was submitted through your portfolio.",
            "",
            f"Name: {enquiry.name}",
            f"Email: {enquiry.email}",
            f"Company: {enquiry.company or 'Not provided'}",
            f"Project type: {enquiry.project_type}",
            "",
            "Project details:",
            enquiry.message,
        )
    )

    try:
        email = EmailMessage(
            subject=subject,
            body=message,
            from_email=settings.DEFAULT_FROM_EMAIL or None,
            to=[recipient],
            reply_to=[enquiry.email],
        )
        email.send(fail_silently=False)
    except Exception:
        logger.exception("Could not send portfolio enquiry notification")
        return False
    return True
