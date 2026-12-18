# Submission checklist (15 points)

After committing and pushing the project to the public GitHub repository,
open and verify the five source links below. They will not resolve until
the files have been uploaded.

| Task | Points | Submission |
| --- | ---: | --- |
| 1 | 3 | https://github.com/tshidisocs/django-online-course/blob/main/onlinecourse/models.py |
| 2 | 3 | https://github.com/tshidisocs/django-online-course/blob/main/onlinecourse/admin.py |
| 3 | 1 | 03-admin-site.png |
| 4 | 2 | https://github.com/tshidisocs/django-online-course/blob/main/onlinecourse/templates/onlinecourse/course_details_bootstrap.html |
| 5 | 2 | https://github.com/tshidisocs/django-online-course/blob/main/onlinecourse/views.py |
| 6 | 2 | https://github.com/tshidisocs/django-online-course/blob/main/onlinecourse/urls.py |
| 7 | 2 | 07-final.png |

## Actual verification

- Django system check passed.
- Database migrations applied successfully.
- 11 automated integration tests passed.
- Admin browser screenshot contains Authentication and Authorization and OnlineCourse.
- Mock exam browser submission earned 30/30 (100%) in the database.
- No third-party service or fabricated result was used.

## Upload to an empty repository

Extract the ZIP into a new folder, then open a terminal in the extracted
directory (the one containing manage.py). Run:

```sh
git init -b main
git add .
git commit -m "Complete Django Online Course final project"
git remote add origin https://github.com/tshidisocs/django-online-course.git
git push -u origin main
```

If the repository already has commits, clone it and copy the extracted
files into the clone instead, then commit and push normally.
