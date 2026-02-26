from django.utils import timezone
from datetime import timedelta

def is_time_over(submission):
    test = submission.assignment.test
    end_time = submission.started_at + timedelta(
        minutes=test.duration_minutes
    )
    return timezone.now() >= end_time
