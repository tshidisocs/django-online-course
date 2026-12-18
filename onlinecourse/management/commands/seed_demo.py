"""Create a sample Python course and a practice exam."""
from django.core.management.base import BaseCommand
from onlinecourse.models import Course, Lesson, Question, Choice


class Command(BaseCommand):
    help = "Create the sample course and mock exam (safe to rerun)."

    def handle(self, *args, **options):
        course, _ = Course.objects.get_or_create(
            name="Introduction to Python",
            defaults={"description": "Learn core Python concepts, then test your knowledge with a short practice exam."},
        )
        lessons = [
            ("Python fundamentals", "Variables store values, and Python supports types such as strings, integers and lists.",
             "Which Python data type is an ordered, mutable collection?", ["List", "Tuple", "Integer"], [0]),
            ("Functions and control flow", "Functions organize reusable code. A function is defined with the def keyword.",
             "Which keyword defines a function in Python?", ["class", "def", "import"], [1]),
            ("Working with data", "A dictionary stores key-value pairs. Use keys to access, add or update values.",
             "Which structure stores key-value pairs?", ["String", "Set", "Dictionary"], [2]),
        ]
        for order, (title, content, text, answers, correct) in enumerate(lessons, 1):
            lesson, _ = Lesson.objects.get_or_create(course=course, title=title,
                defaults={"content": content, "order": order})
            question, _ = Question.objects.get_or_create(lesson=lesson,
                question_text=text, defaults={"grade": 10})
            for offset, answer in enumerate(answers):
                Choice.objects.get_or_create(question=question, choice_text=answer,
                    defaults={"is_correct": offset in correct})
        self.stdout.write(self.style.SUCCESS(f"Demo course ready (ID {course.pk})."))
