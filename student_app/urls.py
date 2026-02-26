from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.student_home_view, name="student_home"),
    path(
        "test/<int:assignment_id>/instructions/",
        views.test_instructions_view,
        name="student_test_instructions"
    ),
    path(
        "test/<int:assignment_id>/attempt/",
        views.test_attempt_view,
        name="student_test_attempt"
    ),
    path("student/test/<int:assignment_id>/instructions/", 
         views.test_instructions_view, 
         name="student_test_instructions"
    ),
    path("student/test/<int:assignment_id>/attempt/", 
        views.test_attempt_view,
        name="student_test_attempt"
    ),
    path("test/<int:assignment_id>/result/",
        views.student_test_result_view,
        name="student_test_result"
    ),
]
