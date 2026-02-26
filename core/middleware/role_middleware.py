"""Optional middleware to guard role-based access at request level."""

from django.utils.deprecation import MiddlewareMixin

class RoleRequiredMiddleware(MiddlewareMixin):
    """Middleware stub for role enforcement.

    TODO: Inspect request.path and request.user.role and enforce allowed routes.
    """
    def process_request(self, request):
        # TODO: implement role checks and short-circuit on unauthorized access
        return None


def is_role_allowed(request):
    """Helper to determine if the current request's user has access.

    TODO: implement actual check logic.
    """
    return True