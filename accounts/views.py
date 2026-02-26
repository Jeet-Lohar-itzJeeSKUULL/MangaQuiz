"""Account views: registration, OTP endpoints, login/logout."""

from django.http import HttpRequest, HttpResponse, HttpResponseRedirect, JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.db import transaction

from .email_service import send_otp_email
from .models import EmailOTP, CustomUser, StudentProfile
from .forms import RegisterForm, LoginForm

def register_view(request):
    """
    Final student registration after OTP verification.
    """

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():

            # Block registration if OTP not verified
            if not request.session.get("otp_verified"):
                messages.error(request, "Please verify your email before registering.")
                return render(request, "accounts/register.html", {"form": form})

            data = form.cleaned_data

            try:
                with transaction.atomic():

                    # 1️⃣ Create CustomUser
                    user = CustomUser.objects.create_user(
                        registration_number=data["registration_number"],
                        email=data["email"],
                        password=data["password"],
                        role=CustomUser.ROLE_STUDENT,
                        first_name=data["first_name"],
                        last_name=data["last_name"],
                    )

                    # 2️⃣ Create StudentProfile
                    StudentProfile.objects.filter(user=user).update(
                        section=data["section"],
                        roll_number=data["roll_number"],
                        subject=data["subject"],
                        phone=data["phone"],
                    )

                # 3️⃣ Clear OTP session state
                request.session.pop("otp_verified", None)
                request.session.pop("otp_email", None)

                # 4️⃣ Redirect to login
                messages.success(request, "Successfully Registered. Please login.")
                return redirect("/login/")

            except Exception as e:
                messages.error(request, "Registration unsuccessful. Please try again.")
                print("Registration error:", e)

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form, "hide_navbar": True})


def send_otp_view(request: HttpRequest):
    """AJAX endpoint: generate and send OTP to provided email.

    TODO: call accounts.email_service.generate_otp and send_otp_email, store EmailOTP.
    """
    return HttpResponse("Send OTP endpoint (placeholder)")


def verify_otp_view(request: HttpRequest):
    """Verify OTP submitted by user.

    TODO: validate OTP expiry and mark verification status in session.
    """
    return HttpResponse("Verify OTP endpoint (placeholder)")


def login_view(request):
    if request.user.is_authenticated:
        return post_login_redirect(request.user)

    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.cleaned_data["user"]
        login(request, user)
        return post_login_redirect(user)

    return render(request, "accounts/login.html", {"form": form, "hide_navbar": True})


def post_login_redirect(user):
    if user.role == "student":
        return redirect("/student/home/")
    elif user.role == "teacher":
        return redirect("/teacher/dashboard/")
    return redirect("login")

@require_POST
def send_otp_view(request):
    """
    Send OTP to the given email.
    """
    email = request.POST.get("email")

    if not email:
        return JsonResponse({"success": False, "message": "Email is required."})

    send_otp_email(email)

    # Mark OTP as not yet verified in session
    request.session["otp_verified"] = False
    request.session["otp_email"] = email

    return JsonResponse({"success": True, "message": "OTP sent to email."})


@require_POST
def verify_otp_view(request):
    """
    Verify OTP entered by user.
    """
    otp = request.POST.get("otp")
    email = request.session.get("otp_email")

    if not otp or not email:
        return JsonResponse({"success": False, "message": "Invalid request."})

    try:
        otp_obj = EmailOTP.objects.get(user_email=email, otp_code=otp)
    except EmailOTP.DoesNotExist:
        return JsonResponse({"success": False, "message": "Invalid OTP."})

    if otp_obj.is_expired():
        otp_obj.delete()
        return JsonResponse({"success": False, "message": "OTP expired."})

    # OTP verified successfully
    otp_obj.delete()
    request.session["otp_verified"] = True

    return JsonResponse({"success": True, "message": "Email verified successfully."})
