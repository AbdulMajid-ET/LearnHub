from django.contrib.auth.decorators import permission_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, get_object_or_404, redirect
from .models import Course
from .forms import CourseForm
from materials.forms import LearningMaterialFormSet
from django.db import transaction
from django.contrib import messages
from django.core.paginator import Paginator

@permission_required("courses.can_publish_course")
def publish_course(request):
    return render(request, "courses/publish_course.html")




@permission_required("courses.change_course")
def edit_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    # Check whether the user is an Admin
    is_admin = request.user.groups.filter(
        name="Admin"
    ).exists()

    # Instructors can edit only their own courses
    if not is_admin and course.instructor != request.user:
        raise PermissionDenied

    if request.method == "POST":

        course_form = CourseForm(
            request.POST,
            instance=course
        )

        material_formset = LearningMaterialFormSet(
            request.POST,
            instance=course
        )

        if course_form.is_valid() and material_formset.is_valid():

            with transaction.atomic():

                course_form.save()

                material_formset.save()

            messages.success(request, "Course updated successfully!")
            return redirect(
                "edit_course",
                course_id=course.id
            )

        else:
            messages.error(request, "Please correct the error below.")

    else:

        course_form = CourseForm(instance=course)

        material_formset = LearningMaterialFormSet(
            instance=course
        )

    return render(
        request,
        "courses/edit_course.html",
        {
            "course": course,
            "course_form": course_form,
            "material_formset": material_formset
        }
    )



@permission_required("courses.add_course")
def create_course(request):

    if request.method == "POST":

        course_form = CourseForm(request.POST)

        material_formset = LearningMaterialFormSet(
            request.POST
        )

        if course_form.is_valid() and material_formset.is_valid():

            with transaction.atomic():

                course = course_form.save(commit=False)

                course.instructor = request.user

                course.save()

                course_form.save_m2m()

                material_formset.instance = course

                material_formset.save()

            messages.success(request, "Course created successfully!")
            return redirect("create_course")

        else:
            messages.error(request, "Please correct the errors below.")

    else:

        course_form = CourseForm()

        material_formset = LearningMaterialFormSet()

    return render(
        request,
        "courses/create_course.html",
        {
            "course_form": course_form,
            "material_formset": material_formset
        }
    )




@permission_required("courses.delete_course")
def delete_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    # Check Admin role
    is_admin = request.user.groups.filter(
        name="Admin"
    ).exists()

    # Check Instructor role
    is_instructor = request.user.groups.filter(
        name="Instructor"
    ).exists()

    # Only Admin or the course's own instructor can delete
    if not is_admin and not (
        is_instructor and course.instructor == request.user
    ):
        raise PermissionDenied

    if request.method == "POST":

        course.delete()

        messages.success(
            request,
            "Course deleted successfully!"
        )

        return redirect("course_list")

    return render(
        request,
        "courses/confirm_delete.html",
        {"course": course}
    )



def course_list(request):

    courses = Course.objects.select_related(
        "instructor"
    ).prefetch_related(
        "materials"
    )

    paginator = Paginator(courses, 6)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    is_student = (
        request.user.is_authenticated
        and request.user.groups.filter(name="Student").exists()
    )

    enrolled_course_ids = []

    if is_student:
        enrolled_course_ids = request.user.enrollments.filter(
            status="active"
        ).values_list("course_id", flat=True)

    context = {
        "courses": page_obj,
        "page_obj": page_obj,
        "is_student": is_student,
        "enrolled_course_ids": enrolled_course_ids,
    }

    return render(request, "courses/course_list.html", context)


'''
This means:
- Admin â†’ Can edit any course.
- Instructor who owns the course â†’ Can edit.
- Instructor who doesn't own the course â†’ Access denied.
- Student â†’ Cannot reach the view because they don't have change_course permission.
Notice that the permission check and ownership check are separate.
Important: Deletion uses POST, not GET. This prevents accidental deletion through simply opening a URL.
'''
