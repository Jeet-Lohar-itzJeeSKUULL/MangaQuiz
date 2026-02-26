"""Authentication backend that uses registration number + password."""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth import get_user_model

UserModel = get_user_model()

class RegistrationNumberBackend(BaseBackend):
    """Authenticate using registration number and password.

    TODO: Implement lookup by registration_number stored in StudentProfile.
    """
    def authenticate(self, request, registration_number=None, password=None, **kwargs):
        # TODO: implement authentication logic
        return None

    def get_user(self, user_id):
        try:
            return UserModel.objects.get(pk=user_id)
        except UserModel.DoesNotExist:
            return None