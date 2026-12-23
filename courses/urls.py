
from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.course_list,
        name="course_list"
    ),

    path(
        "publish/",
        views.publish_course,
        name="publish_course"
    ),

    path(
        "edit/<int:course_id>/",
        views.edit_course,
        name="edit_course"
    ),

    path("create/", views.create_course, name="create_course"),

    path(
        "delete/<int:course_id>/",
        views.delete_course,
        name="delete_course"
    ),
]
