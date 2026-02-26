from datetime import timedelta
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from core.utils.permissions import role_required, student_required
from exams.models import Assignment, Question, Submission, Answer
from exams.services.evaluation import evaluate_submission
from django.utils import timezone


# -----------------------------
# STUDENT HOME
# -----------------------------
@login_required
@role_required('student')
def student_home_view(request):
    user = request.user
    student_profile = user.studentprofile

    assignments = (
        Assignment.objects
        .filter(student=student_profile)
        .select_related("test")
        .order_by("test__id")
    )

    submissions = Submission.objects.filter(
        assignment__student=student_profile,
        is_completed=True
    ).select_related("assignment__test")

    completed_test_ids = set(
        submissions.values_list("assignment__test_id", flat=True)
    )

    submission_map = {
        submission.assignment_id: submission
        for submission in submissions
    }

    completed_count = len(completed_test_ids)

    published_count = submissions.filter(is_result_published=True).count()

    pending_count = submissions.count() - published_count
    
    context = {
        "student": user,
        "profile": student_profile,
        "assignments": assignments,
        "completed_test_ids": completed_test_ids,
        "submission_map": submission_map,
        "submissions": submissions,
        "completed_count": completed_count,
        "published_count": published_count,
        "pending_count": pending_count,
    }
    return render(request, "student/home.html", context)


# -----------------------------
# TEST INSTRUCTIONS
# -----------------------------
@login_required
@student_required
def test_instructions_view(request, assignment_id):
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        student=request.user.studentprofile
    )

    # 🚫 BLOCK IF TEST IS CLOSED
    if not assignment.test.is_active:
        return redirect("student_home")

    submission = Submission.objects.filter(
        assignment=assignment
    ).first()

    # Prevent re-attempt
    if assignment.is_completed or (submission and submission.is_completed):
        return redirect("student_home")

    if request.method == "POST":
        return redirect(
            "student_test_attempt",
            assignment_id=assignment.id
        )

    return render(
        request,
        "student/test_instructions.html",
        {
            "assignment": assignment,
            "test": assignment.test,
        }
    )


# -----------------------------
# TEST ATTEMPT
# -----------------------------
@login_required
@student_required
def test_attempt_view(request, assignment_id):
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        student=request.user.studentprofile
    )

    from exams.services.timer import is_time_over

    # 🚫 BLOCK IF TEST IS CLOSED
    if not assignment.test.is_active:
        return redirect("student_home")

    # Block re-attempt
    if assignment.is_completed:
        return redirect("student_home")

    submission, _ = Submission.objects.get_or_create(
        assignment=assignment,
        defaults={"started_at": timezone.now()}
    )

    # ⏱️ AUTO-SUBMIT IF TIME IS OVER
    if submission.started_at and is_time_over(submission):
        if not submission.is_completed:
            evaluate_submission(submission)
            assignment.is_completed = True
            assignment.save()
        return redirect("student_home")

    questions = Question.objects.filter(
        test=assignment.test
    ).prefetch_related("options")

    if request.method == "POST":

        is_autosave = request.POST.get("autosave") == "1"
        is_finish = "finish" in request.POST

        # If time over during POST
        if is_time_over(submission):
            evaluate_submission(submission)
            assignment.is_completed = True
            assignment.save()

            if is_autosave:
                return JsonResponse({"status": "time_over"})

            return redirect("student_home")

        # 🔹 Save answers (works for autosave + manual save + finish)
        for question in questions:
            selected_option_id = request.POST.get(f"question_{question.id}")

            if selected_option_id:
                Answer.objects.update_or_create(
                    submission=submission,
                    question=question,
                    defaults={"selected_option_id": selected_option_id}
                )

        # 🔥 Finish Test (only if finish button clicked)
        if is_finish:
            evaluate_submission(submission)
            assignment.is_completed = True
            assignment.save()
            return redirect("student_home")

        # 🔹 If it's autosave → return JSON (NO redirect)
        if is_autosave:
            return JsonResponse({"status": "saved"})

        # 🔹 If manual Save Answers button clicked
        return redirect(request.path)

    # Restore saved answers
    answers = {
        answer.question_id: answer.selected_option_id
        for answer in Answer.objects.filter(submission=submission)
    }

    end_time = submission.started_at + timedelta(
        minutes=assignment.test.duration_minutes
    )

    remaining_seconds = max(
        0,
        int((end_time - timezone.now()).total_seconds())
    )

    return render(
        request,
        "student/test_attempt.html",
        {
            "assignment": assignment,
            "questions": questions,
            "submission": submission,
            "answers": answers,
            "remaining_seconds": remaining_seconds,
        }
    )


@login_required
@student_required
def student_test_result_view(request, assignment_id):
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        student=request.user.studentprofile
    )

    submission = get_object_or_404(
        Submission,
        assignment=assignment,
        is_completed=True
    )

    if not submission.is_result_published:
        return redirect("student_home")

    answers_qs = (
        Answer.objects
        .filter(submission=submission)
        .select_related("question", "selected_option")
        .prefetch_related("question__options")
    )

    answers = []
    for answer in answers_qs:
        is_correct = (
            answer.selected_option
            and answer.selected_option.is_correct
        )
        obtained_marks = (
            answer.question.marks if is_correct else 0
        )

        answers.append({
            "question": answer.question,
            "options": answer.question.options.all(),
            "selected_option": answer.selected_option,
            "obtained_marks": obtained_marks,
            "total_marks": answer.question.marks,
        })

    return render(
        request,
        "student/test_result.html",
        {
            "assignment": assignment,
            "submission": submission,
            "answers": answers,
            "total_marks": assignment.test.total_marks,
        }
    )