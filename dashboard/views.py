
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from courses.models import Course
from enrollments.models import Enrollment


def home(request):
    return render(request, "home.html")


def is_admin(user):
    return user.groups.filter(name="Admin").exists()


def is_instructor(user):
    return user.groups.filter(name="Instructor").exists()


def is_student(user):
    return user.groups.filter(name="Student").exists()


@login_required
def dashboard_home(request):

    if is_admin(request.user):
        return redirect("admin_dashboard")

    elif is_instructor(request.user):
        return redirect("instructor_dashboard")

    elif is_student(request.user):
        return redirect("student_dashboard")

    return render(request, "dashboard/no_role.html")


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):

    context = {
        "total_courses": Course.objects.count(),
        "username": request.user.username,
    }

    return render(request, "dashboard/admin_dashboard.html", context)


@login_required
@user_passes_test(is_instructor)
def instructor_dashboard(request):

    context = {
        "my_courses": Course.objects.filter(instructor=request.user),
        "username": request.user.username,
    }

    return render(request, "dashboard/instructor_dashboard.html", context)

@login_required
@user_passes_test(is_student)
def student_dashboard(request):

    enrollments = Enrollment.objects.filter(
        student=request.user,
        status="active"
    ).select_related(
        "course",
        "course__instructor"
    )

    context = {
        "username": request.user.username,
        "enrollments": enrollments,
    }

    return render(
        request,
        "dashboard/student_dashboard.html",
        context
    )
