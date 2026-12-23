
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("register/", views.register_view, name="register"),


    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
        ),
        name="login"
    ),


    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),


    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),

    path("instructor-dashboard/", views.instructor_dashboard, name="instructor_dashboard"),

    path("student-dashboard/", views.student_dashboard, name="student_dashboard"),
]
