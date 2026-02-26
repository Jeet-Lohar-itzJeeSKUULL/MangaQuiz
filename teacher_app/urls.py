from django.urls import path
from . import views

app_name = "teacher"

urlpatterns = [
    path("dashboard/", views.teacher_dashboard_view, name="teacher_dashboard"),
    path("manage-tests/", views.manage_tests_view, name="manage_tests"),
    path("assign-test/", views.assign_test_view, name="assign_test"),
    path("submissions/", views.teacher_submissions_view, name="submissions"),
    path("exams/", views.teacher_exams_view, name="teacher_exams"),
    path("exams/create/", views.teacher_create_test_view, name="create_test"),
    path(
        "exams/<int:test_id>/questions/",
        views.teacher_add_questions_view,
        name="add_questions"
    ),
    path(
        "test/<int:test_id>/submissions/",
        views.teacher_test_submissions_detail_view,
        name="test_submissions_detail"
    ),
    path(
        "test/<int:test_id>/toggle-results/",
        views.toggle_publish_results_view,
        name="toggle_publish_results"
    ),
    path(
        "test/<int:test_id>/student/<int:student_id>/result/",
        views.teacher_view_student_result,
        name="teacher_student_result"
    ),
]

