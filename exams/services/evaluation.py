from django.utils import timezone

def evaluate_submission(submission):
    score = 0

    answers = submission.answers.select_related(
        "selected_option", "question"
    )

    for answer in answers:
        if answer.selected_option and answer.selected_option.is_correct:
            score += answer.question.marks

    submission.score = score
    submission.is_completed = True
    submission.submitted_at = timezone.now()
    submission.save(update_fields=["score", "is_completed", "submitted_at"])

    # Mark assignment completed too
    assignment = submission.assignment
    assignment.is_completed = True
    assignment.save(update_fields=["is_completed"])

    return score
