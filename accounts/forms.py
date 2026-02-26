"""Forms for registration, OTP verification and login."""

from django import forms
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError

from .models import CustomUser, StudentProfile


class RegisterForm(forms.Form):
    """
    Student registration form.
    Collects CustomUser + StudentProfile data.
    """

    # ---------- User fields ----------
    first_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "First Name"
        })
    )
    last_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Last Name"
        })
    )

    registration_number = forms.CharField(
        max_length=8,
        widget=forms.TextInput(attrs={
            "placeholder": "Registration Number"
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Email Address"
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Create Password"
        }),
        min_length=8
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm Password"
        })
    )

    # ---------- StudentProfile fields ----------
    subject = forms.ChoiceField(
        choices=StudentProfile.SUBJECT_CHOICES
    )

    section = forms.ChoiceField(
        choices=StudentProfile.SECTION_CHOICES
    )

    roll_number = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={
            "placeholder": "Roll Number"
        })
    )

    phone = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={
            "placeholder": "Phone Number"
        })
    )

    # ---------- Validation ----------
    def clean_registration_number(self):
        reg_no = self.cleaned_data["registration_number"]
        if CustomUser.objects.filter(registration_number=reg_no).exists():
            raise ValidationError("Registration number already exists.")
        return reg_no

    def clean_email(self):
        email = self.cleaned_data["email"]
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("Email already registered.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match.")

        return cleaned_data


class OTPForm(forms.Form):
    """OTP verification form skeleton."""
    # TODO: add otp field


class LoginForm(forms.Form):
    registration_number = forms.CharField(
        max_length=50,
        label="Registration Number"
    )
    password = forms.CharField(
        widget=forms.PasswordInput
    )

    def clean(self):
        cleaned_data = super().clean()
        reg_no = cleaned_data.get("registration_number")
        password = cleaned_data.get("password")

        if reg_no and password:
            user = authenticate(
                registration_number=reg_no,
                password=password
            )
            if not user:
                raise forms.ValidationError("Invalid login credentials")

            cleaned_data["user"] = user

        return cleaned_data