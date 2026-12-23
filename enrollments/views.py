
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Enrollment
from courses.models import Course


@login_required
@require_POST
def enroll_course(request, course_id):

    # Only students can enroll
    is_student = request.user.groups.filter(
        name="Student"
    ).exists()

    if not is_student:
        messages.error(
            request,
            "Only students can enroll in courses."
        )
        return redirect("course_list")

    # Find the selected course
    course = get_object_or_404(
        Course,
        id=course_id
    )

    # Prevent duplicate enrollment
    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    if created:
        messages.success(
            request,
            f"You have successfully enrolled in {course.title}!"
        )
    else:
        messages.warning(
            request,
            "You are already enrolled in this course."
        )

    return redirect("course_list")


# Existing enrollment management view

from django.contrib.auth.decorators import permission_required


@permission_required("courses.can_manage_enrollments")
def manage_enrollments(request):

    enrollments = Enrollment.objects.select_related(
        "student",
        "course",
        "course__instructor"
    )

    return render(
        request,
        "enrollments/manage_enrollments.html",
        {"enrollments": enrollments}
    )
