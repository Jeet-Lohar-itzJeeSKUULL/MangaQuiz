from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings

from accounts.models import CustomUser, StudentProfile, TeacherProfile


@receiver(post_save, sender=CustomUser)
def create_profiles(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.role == "student":
        StudentProfile.objects.create(
            user=instance,
            section="9P133",
            subject="Python Fullstack Development",
            roll_number=0,
            phone="0000000000"
        )

    elif instance.role == "teacher":
        TeacherProfile.objects.create(user=instance)