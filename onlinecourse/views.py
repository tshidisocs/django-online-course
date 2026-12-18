"""Course display, enrollment, exam submission and result evaluation."""
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Course, Enrollment, Question, Submission


def index(request):
    return render(request, "onlinecourse/course_list.html",
                  {"courses": Course.objects.all()})


def course_details(request, course_id):
    course = get_object_or_404(Course.objects.prefetch_related(
        "lessons__questions__choices"), pk=course_id)
    enrolled = request.user.is_authenticated and Enrollment.objects.filter(
        user=request.user, course=course).exists()
    questions = Question.objects.filter(lesson__course=course).prefetch_related("choices")
    return render(request, "onlinecourse/course_details_bootstrap.html", {
        "course": course, "questions": questions, "enrolled": enrolled,
    })


@login_required
@require_POST
def enroll(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    Enrollment.objects.get_or_create(course=course, user=request.user)
    return redirect("onlinecourse:course_details", course_id=course.pk)


@login_required
@require_POST
@transaction.atomic
def submit(request, course_id):
    """Validate selected choices against the enrolled course and save the score."""
    course = get_object_or_404(Course, pk=course_id)
    enrollment = get_object_or_404(Enrollment, course=course, user=request.user)
    questions = list(Question.objects.filter(lesson__course=course).prefetch_related("choices"))
    if not questions:
        return HttpResponseBadRequest("This course has no exam questions.")
    allowed = {choice.pk for question in questions for choice in question.choices.all()}
    try:
        selected = {int(value) for value in request.POST.getlist("choice")}
    except ValueError:
        return HttpResponseBadRequest("Invalid choice.")
    if not selected.issubset(allowed):
        return HttpResponseBadRequest("Invalid choice for this course.")
    score = 0
    for question in questions:
        question_choices = {choice.pk for choice in question.choices.all()}
        if question.is_get_score(selected.intersection(question_choices)):
            score += question.grade
    submission = Submission.objects.create(
        enrollment=enrollment, score=score,
        total_points=sum(question.grade for question in questions),
    )
    submission.choices.set(Choice.objects.filter(pk__in=selected))
    return redirect("onlinecourse:show_exam_result", course_id=course.pk,
                    submission_id=submission.pk)


@login_required
def show_exam_result(request, course_id, submission_id):
    """Show scores and per-question feedback only to the submission owner."""
    submission = get_object_or_404(
        Submission.objects.select_related("enrollment__course"),
        pk=submission_id, enrollment__course_id=course_id,
        enrollment__user=request.user,
    )
    course = submission.enrollment.course
    questions = Question.objects.filter(lesson__course=course).prefetch_related("choices")
    selected = set(submission.choices.values_list("pk", flat=True))
    results = []
    for question in questions:
        choices = list(question.choices.all())
        chosen = {choice.pk for choice in choices} & selected
        results.append({
            "question": question,
            "correct": question.is_get_score(chosen),
            "selected_choices": [choice for choice in choices if choice.pk in chosen],
            "correct_choices": [choice for choice in choices if choice.is_correct],
        })
    return render(request, "onlinecourse/exam_result_bootstrap.html", {
        "course": course, "submission": submission, "results": results,
        "grade": submission.percentage, "passed": submission.percentage >= 70,
    })
