from django.contrib import admin
from .models import (
    Test,
    Question,
    Option,
    Assignment,
    Submission,
    Answer,
)


class OptionInline(admin.TabularInline):
    model = Option
    extra = 4


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ("title", "teacher", "duration_minutes", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "test", "marks")
    inlines = [OptionInline]


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ("text", "question", "is_correct")
    list_filter = ("is_correct",)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ("test", "student", "assigned_at")
    list_filter = ("test",)


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = (
        'get_test',
        'get_student',
        'score',
        'is_completed',
        'is_result_published',
        'started_at',
        'submitted_at',
    )

    def get_test(self, obj):
        return obj.assignment.test.title
    get_test.short_description = "Test"

    def get_student(self, obj):
        return obj.assignment.student.user.registration_number
    get_student.short_description = "Student"

    actions = ["publish_results"]

    def publish_results(self, request, queryset):
        queryset.update(is_result_published=True)

    publish_results.short_description = "Publish selected results"


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ("submission", "question", "selected_option")
