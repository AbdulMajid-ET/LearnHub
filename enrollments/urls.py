
from django.urls import path
from . import views

urlpatterns = [
    path(
        "manage/",
        views.manage_enrollments,
        name="manage_enrollments"
    ),

    path(
        "enroll/<int:course_id>/",
        views.enroll_course,
        name="enroll_course"
    ),
]
