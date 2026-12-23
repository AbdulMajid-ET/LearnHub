
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from courses.models import Course
from enrollments.models import Enrollment


@login_required
def course_materials(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    # Check whether the user is an Admin
    is_admin = request.user.groups.filter(
        name="Admin"
    ).exists()

    # Check whether the user is the course instructor
    is_instructor = (
        request.user.groups.filter(name="Instructor").exists()
        and course.instructor == request.user
    )

    # Check whether the student is actively enrolled
    is_enrolled = Enrollment.objects.filter(
        student=request.user,
        course=course,
        status="active"
    ).exists()

    # Allow only authorized users
    if not (is_admin or is_instructor or is_enrolled):
        raise PermissionDenied

    materials = course.materials.all()

    context = {
        "course": course,
        "materials": materials,
    }

    return render(
        request,
        "materials/course_materials.html",
        context
    )
