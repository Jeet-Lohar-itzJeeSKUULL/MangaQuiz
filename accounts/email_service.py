import random
from datetime import timedelta

from django.core.mail import send_mail
from django.utils import timezone
from django.conf import settings

from .models import EmailOTP


OTP_EXPIRY_MINUTES = 10


def generate_otp():
    """
    Generate a 6-digit numeric OTP.
    """
    return str(random.randint(100000, 999999))


def send_otp_email(email):
    """
    Generate OTP, store it in DB, and send via email.
    """

    # Clear old OTPs for this email
    EmailOTP.objects.filter(user_email=email).delete()

    otp = generate_otp()
    expires_at = timezone.now() + timedelta(minutes=OTP_EXPIRY_MINUTES)

    EmailOTP.objects.create(
        user_email=email,
        otp_code=otp,
        expires_at=expires_at
    )

    subject = "Email Verification Code"
    message = (
        f"Your verification code is {otp}.\n\n"
        f"This code will expire in {OTP_EXPIRY_MINUTES} minutes."
    )

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )

    return otp  # useful for debugging / tests
