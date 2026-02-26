from ctypes.util import test
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from core.utils.permissions import teacher_required
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from exams.models import Test, Assignment, Submission, Question, Option, Answer
from accounts.models import StudentProfile
from django.db.models import Count, Sum


# -----------------------------
# TEACHER DASHBOARD
# -----------------------------
@login_required
@teacher_required
def teacher_dashboard_view(request):
    teacher = request.user

    tests = (
        Test.objects
        .filter(teacher=teacher)
        .annotate(
            assigned_count=Count("assignment", distinct=True),
            submission_count=Count("assignment__submission", distinct=True)
        )
        .order_by("-created_at")
    )

    context = {
        "tests": tests,
        "total_tests": tests.count(),
        "active_tests": tests.filter(is_active=True).count(),
        "total_assignments": Assignment.objects.filter(
            test__teacher=teacher
        ).count(),
        "total_submissions": Submission.objects.filter(
            assignment__test__teacher=teacher,
            is_completed=True
        ).count(),
    }

    return render(request, "teacher/dashboard.html", context)


# -----------------------------
# ASSIGN TESTS
# -----------------------------
@login_required
@teacher_required
def assign_test_view(request):
    tests = Test.objects.filter(
        teacher=request.user,
        is_active=True
    )

    if request.method == "POST":
        test_id = request.POST.get("test")
        section = request.POST.get("section")

        test = Test.objects.get(id=test_id, teacher=request.user)
        students = StudentProfile.objects.filter(section=section)

        created = 0
        for student in students:
            _, is_created = Assignment.objects.get_or_create(
                test=test,
                student=student
            )
            if is_created:
                created += 1

        return render(
            request,
            "teacher/assign_test.html",
            {
                "tests": tests,
                "success": f"{created} students assigned successfully"
            }
        )

    return render(
        request,
        "teacher/assign_test.html",
        {
            "tests": tests
        }
    )


# -----------------------------
# TEACHER SUBMISSIONS VIEW
# -----------------------------

@login_required
@teacher_required
def teacher_submissions_view(request):
    teacher = request.user

    tests = (
        Test.objects
        .filter(teacher=teacher)
        .annotate(
            assigned_count=Count("assignment", distinct=True),
            submission_count=Count("assignment__submission", distinct=True),
        )
        .order_by("-created_at")
    )

    return render(
        request,
        "teacher/submissions.html",
        {"tests": tests}
    )

# -----------------------------
# TEACHER EXAMS VIEW
# -----------------------------

@login_required
@teacher_required
def teacher_exams_view(request):
    teacher = request.user

    tests = (
        Test.objects
        .filter(teacher=request.user)
        .annotate(
            calculated_total_marks=Sum("questions__marks"),
            assignment_count=Count("assignment"),
            submission_count=Count("assignment__submission")
        )
    )

    context = {
        "total_tests": tests.count(),
        "active_tests": tests.filter(is_active=True).count(),
        "assignments_count": Assignment.objects.filter(
            test__teacher=teacher
        ).count(),
        "submissions_count": Submission.objects.filter(
            assignment__test__teacher=teacher,
            is_completed=True
        ).count(),
        "tests": tests,
    }

    return render(request, "teacher/exams.html", context)


@login_required
@teacher_required
def teacher_create_test_view(request):
    if request.method == "POST":
        title = request.POST.get("title")
        instructions = request.POST.get("instructions")
        duration = request.POST.get("duration")

        if not title or not duration:
            messages.error(request, "Title and duration are required")
            return redirect("teacher:create_test")

        test = Test.objects.create(
            teacher=request.user,
            title=title,
            instructions=instructions,
            duration_minutes=int(duration),
            total_marks=0,   # will be updated when questions added
            is_active=False  # keep draft initially
        )

        messages.success(request, "Test created successfully")
        return redirect("teacher:add_questions", test.id)

    return render(request, "teacher/create_test.html")


@login_required
@teacher_required
def teacher_add_questions_view(request, test_id):
    test = get_object_or_404(Test, id=test_id, teacher=request.user)

    if request.method == "POST":
        question_text = request.POST.get("question")
        marks = request.POST.get("marks")

        option_texts = request.POST.getlist("options[]")
        correct_index = request.POST.get("correct_option")

        if question_text and marks and option_texts:
            question = Question.objects.create(
                test=test,
                text=question_text,
                marks=marks
            )

            total = Question.objects.filter(test=test).aggregate(
                total=Sum("marks")
            )["total"] or 0

            test.total_marks = total
            test.save()

            for idx, text in enumerate(option_texts):
                Option.objects.create(
                    question=question,
                    text=text,
                    is_correct=(str(idx) == correct_index)
                )

        return redirect("teacher:add_questions", test.id)

    questions = test.questions.prefetch_related("options")

    return render(
        request,
        "teacher/add_questions.html",
        {
            "test": test,
            "questions": questions
        }
    )


@login_required
@teacher_required
def manage_tests_view(request):
    tests = Test.objects.filter(teacher=request.user)
    return render(request, "teacher/manage_tests.html", {"tests": tests})


@login_required
@teacher_required
def teacher_test_submissions_detail_view(request, test_id):
    test = get_object_or_404(
        Test,
        id=test_id,
        teacher=request.user
    )

    assignments = (
        Assignment.objects
        .filter(test=test)
        .select_related("student__user")
        .prefetch_related("submission")
    )

    submission_data = []
    submitted_count = 0

    for assignment in assignments:
        submission = Submission.objects.filter(
            assignment=assignment,
            is_completed=True
        ).first()

        if submission:
            submitted_count += 1

        submission_data.append({
            "student": assignment.student,
            "submission": submission,
        })
    
    assigned_count = assignments.count()
    pending_count = assigned_count - submitted_count

    context = {
        "test": test,
        "submission_data": submission_data,
        "assigned_count": assigned_count,
        "submitted_count": submitted_count,
        "pending_count": pending_count,
    }

    return render(
        request,
        "teacher/test_submissions_detail.html",
        context
    )


@login_required
@teacher_required
@require_POST
def toggle_publish_results_view(request, test_id):
    test = get_object_or_404(
        Test,
        id=test_id,
        teacher=request.user
    )

    action = request.POST.get("action")

    submissions = Submission.objects.filter(
        assignment__test=test,
        is_completed=True
    )

    if action == "publish":
        submissions.update(is_result_published=True)
        messages.success(request, "Results published successfully.")

    elif action == "unpublish":
        submissions.update(is_result_published=False)
        messages.success(request, "Results unpublished successfully.")

    return redirect("teacher:test_submissions_detail", test_id=test.id)


@login_required
def teacher_view_student_result(request, test_id, student_id):
    test = get_object_or_404(Test, id=test_id, teacher=request.user)
    student = get_object_or_404(StudentProfile, id=student_id)

    assignment = get_object_or_404(
        Assignment,
        test=test,
        student=student
    )

    submission = get_object_or_404(
        Submission,
        assignment=assignment,
        is_completed=True
    )

    if not submission.is_result_published:
        return render(request, "teacher/result_not_published.html", {
            "test": test,
            "student": student
        })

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
        "teacher/student_result_detail.html",
        {
            "test": test,
            "student": student,
            "assignment": assignment,
            "submission": submission,
            "answers": answers,
            "total_marks": test.total_marks,
        }
    )