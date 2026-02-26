"""Accounts models: CustomUser, StudentProfile, TeacherProfile, EmailOTP."""

from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.exceptions import ValidationError
from django.utils import timezone


class CustomUserManager(BaseUserManager):
    def create_user(self, registration_number, email, role, password=None, **extra_fields):
        if not registration_number:
            raise ValueError("Registration number is required")
        if not email:
            raise ValueError("Email is required")
        if not role:
            raise ValueError("Role is required")

        email = self.normalize_email(email)

        user = self.model(
            registration_number=registration_number,
            email=email,
            role=role,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, registration_number, email, role, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if role != CustomUser.ROLE_TEACHER:
            raise ValueError("Superuser must have role='teacher'")

        if not extra_fields.get("is_staff"):
            raise ValueError("Superuser must have is_staff=True")

        if not extra_fields.get("is_superuser"):
            raise ValueError("Superuser must have is_superuser=True")

        return self.create_user(
            registration_number=registration_number,
            email=email,
            role=role,
            password=password,
            **extra_fields
        )


class CustomUser(AbstractUser):
    """
    Custom user with immutable role set at creation.
    Authentication uses registration_number instead of username.
    """

    username = None  # remove username completely

    ROLE_STUDENT = 'student'
    ROLE_TEACHER = 'teacher'

    ROLE_CHOICES = (
        (ROLE_STUDENT, 'Student'),
        (ROLE_TEACHER, 'Teacher'),
    )

    registration_number = models.CharField(
        max_length=50,
        unique=True,
        db_index=True
    )

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES
    )

    USERNAME_FIELD = 'registration_number'
    REQUIRED_FIELDS = ['email', 'role']

    objects = CustomUserManager()

    def save(self, *args, **kwargs):
        """
        Prevent role changes after creation.
        """
        if self.pk:
            try:
                original = CustomUser.objects.only("role").get(pk=self.pk)
            except CustomUser.DoesNotExist:
                original = None

            if original and original.role != self.role:
                raise ValidationError("User role cannot be changed once set.")

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.registration_number} ({self.role})"


class StudentProfile(models.Model):
    SUBJECT_PYTHON = "Python Fullstack Development"
    SUBJECT_CHOICES = (
        (SUBJECT_PYTHON, "Python Fullstack Development"),
    )

    SECTION_9P133 = "9P133"
    SECTION_CHOICES = (
        (SECTION_9P133, "9P133"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="studentprofile"
    )

    subject = models.CharField(
        max_length=100,
        choices=SUBJECT_CHOICES,
        default=SUBJECT_PYTHON
    )

    section = models.CharField(
        max_length=10,
        choices=SECTION_CHOICES,
        default=SECTION_9P133
    )

    roll_number = models.PositiveIntegerField(default=0)
    phone = models.CharField(max_length=15, default="0000000000")

    def __str__(self):
        return self.user.registration_number
    

class TeacherProfile(models.Model):
    """Profile fields specific to teachers."""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"TeacherProfile: {self.user.registration_number}"


class EmailOTP(models.Model):
    """
    Stores OTP codes for email verification during registration.
    """

    user_email = models.EmailField(db_index=True)
    otp_code = models.CharField(max_length=6)
    expires_at = models.DateTimeField()

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"{self.user_email} | {self.otp_code}"
