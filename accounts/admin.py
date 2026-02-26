"""Admin registrations for accounts models."""

from django.contrib import admin
from . import models

# Register models with admin site; customize later.
admin.site.register(models.CustomUser)
admin.site.register(models.StudentProfile)
admin.site.register(models.TeacherProfile)
admin.site.register(models.EmailOTP)