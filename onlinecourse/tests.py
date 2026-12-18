"""Integration tests for course display, access controls, and exam grading."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Choice, Course, Enrollment, Lesson, Question, Submission


class ExamTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.student = User.objects.create_user(username="student")
        cls.other = User.objects.create_user(username="other")
        cls.course = Course.objects.create(name="Python", description="Learn Python.")
        cls.lesson = Lesson.objects.create(course=cls.course, title="Data", content="Lists")
        cls.question = Question.objects.create(lesson=cls.lesson, question_text="Pick both.", grade=10)
        cls.correct1 = Choice.objects.create(question=cls.question, choice_text="A", is_correct=True)
        cls.correct2 = Choice.objects.create(question=cls.question, choice_text="B", is_correct=True)
        cls.wrong = Choice.objects.create(question=cls.question, choice_text="C")
        cls.enrollment = Enrollment.objects.create(user=cls.student, course=cls.course)

    def submit_url(self):
        return reverse("onlinecourse:submit", args=[self.course.pk])

    def test_course_details(self):
        response = self.client.get(reverse("onlinecourse:course_details", args=[self.course.pk]))
        self.assertContains(response, "Python")
        self.assertContains(response, "Lists")

    def test_correct_submission(self):
        self.client.force_login(self.student)
        response = self.client.post(self.submit_url(), {"choice": [self.correct1.pk, self.correct2.pk]}, follow=True)
        self.assertContains(response, "Congratulations!")
        self.assertContains(response, "100%")
        self.assertEqual(Submission.objects.get().score, 10)

    def test_partial_answer_fails(self):
        self.client.force_login(self.student)
        response = self.client.post(self.submit_url(), {"choice": [self.correct1.pk]}, follow=True)
        self.assertEqual(Submission.objects.get().score, 0)
        self.assertContains(response, "Keep learning")

    def test_extra_wrong_choice_fails(self):
        self.client.force_login(self.student)
        self.client.post(self.submit_url(), {"choice": [self.correct1.pk, self.correct2.pk, self.wrong.pk]})
        self.assertEqual(Submission.objects.get().score, 0)

    def test_blank_answers(self):
        self.client.force_login(self.student)
        self.client.post(self.submit_url())
        self.assertEqual(Submission.objects.get().score, 0)

    def test_bad_choice_rejected(self):
        self.client.force_login(self.student)
        self.assertEqual(self.client.post(self.submit_url(), {"choice": ["invalid"]}).status_code, 400)
        self.assertFalse(Submission.objects.exists())

    def test_cross_course_choice_rejected(self):
        other_course = Course.objects.create(name="Other")
        lesson = Lesson.objects.create(course=other_course, title="Other", content="Other")
        question = Question.objects.create(lesson=lesson, question_text="Other")
        choice = Choice.objects.create(question=question, choice_text="Other", is_correct=True)
        self.client.force_login(self.student)
        self.assertEqual(self.client.post(self.submit_url(), {"choice": [choice.pk]}).status_code, 400)
        self.assertFalse(Submission.objects.exists())

    def test_enrollment_required(self):
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.submit_url(), {"choice": [self.correct1.pk]}).status_code, 404)

    def test_login_required(self):
        self.assertEqual(self.client.post(self.submit_url()).status_code, 302)

    def test_result_private(self):
        submission = Submission.objects.create(enrollment=self.enrollment, score=10, total_points=10)
        self.client.force_login(self.other)
        url = reverse("onlinecourse:show_exam_result", args=[self.course.pk, submission.pk])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_get_cannot_submit(self):
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(self.submit_url()).status_code, 405)
