"""Permission helper decorators and utilities."""

from functools import wraps
from django.core.exceptions import PermissionDenied


def student_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != "student":
            raise PermissionDenied("Student access only")
        return view_func(request, *args, **kwargs)
    return _wrapped_view


def teacher_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != "teacher":
            raise PermissionDenied("Teacher access only")
        return view_func(request, *args, **kwargs)
    return _wrapped_view


def role_required(role):
    """Decorator factory to mark a view as requiring a given role.

    TODO: Implement actual role check logic: inspect request.user.role,
    return redirect or HttpResponseForbidden if not allowed.
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            # TODO: enforce role (student|teacher)
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


def redirect_or_403(request):
    """Placeholder helper to choose redirect or HTTP 403 on unauthorized access.

    TODO: return appropriate HttpResponseRedirect or HttpResponseForbidden.
    """
    # TODO: implement
    raise NotImplementedError("redirect_or_403 is a placeholder")