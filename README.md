# Django Online Course

A standalone Django final-project implementation with lessons, enrollment,
a mock exam, graded results and an administration site. It was built from
scratch against the supplied grading rubric because the repository was empty.

## Local setup

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/ for the course list and
http://127.0.0.1:8000/admin/ for administration. Log in using the superuser
you created, enroll in Introduction to Python, answer the practice questions,
and submit. The application includes local Bootstrap CSS and a license.

## Tests

```sh
python manage.py check
python manage.py test
```

The exam accepts multiple selected choices per question and grants full credit
only when the entire correct set is selected. The pass threshold is 70%.
Results are tied to the signed-in learner's enrollment. The stored score
reflects the exam at submission time; the review uses the current questions,
so changes to exam questions after submission may affect the displayed review.

## Grading files

- Task 1: `onlinecourse/models.py`
- Task 2: `onlinecourse/admin.py`
- Task 3: `03-admin-site.png` (provided separately)
- Task 4: `onlinecourse/templates/onlinecourse/course_details_bootstrap.html`
- Task 5: `onlinecourse/views.py`
- Task 6: `onlinecourse/urls.py`
- Task 7: `07-final.png` (provided separately)

The screenshots were captured from the actual running development server,
using a local demo admin and a practice exam attempt for a local demo student.

This is a development project; set a strong DJANGO_SECRET_KEY, disable DEBUG,
configure allowed hosts, and use a production WSGI/ASGI server before deployment.
Do not commit db.sqlite3 or credentials.
