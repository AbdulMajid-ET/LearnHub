
from django.test import TestCase
from django.contrib.auth.models import User, Group, Permission
from django.urls import reverse
from .models import Course
from .forms import CourseForm


class CourseFormTests(TestCase):

    def test_valid_course_form(self):
        form = CourseForm(data={
            "title": "Python Fundamentals",
            "description": "Learn Python programming from the beginning.",
            "level": "beginner",
            "price": "0.00",
        })

        self.assertTrue(form.is_valid())

    def test_short_course_title_is_invalid(self):
        form = CourseForm(data={
            "title": "AI",
            "description": "Learn Python programming from the beginning.",
            "level": "beginner",
            "price": "0.00",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)


class CourseViewTests(TestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username="instructor1",
            password="testpass123"
        )

        self.other_instructor = User.objects.create_user(
            username="instructor2",
            password="testpass123"
        )

        self.admin = User.objects.create_user(
            username="admin1",
            password="testpass123"
        )

        instructor_group, _ = Group.objects.get_or_create(
            name="Instructor"
        )
        admin_group, _ = Group.objects.get_or_create(
            name="Admin"
        )

        self.instructor.groups.add(instructor_group)
        self.other_instructor.groups.add(instructor_group)
        self.admin.groups.add(admin_group)

        add_permission = Permission.objects.get(
            codename="add_course"
        )
        change_permission = Permission.objects.get(
            codename="change_course"
        )
        delete_permission = Permission.objects.get(
            codename="delete_course"
        )

        instructor_group.permissions.add(
            add_permission,
            change_permission,
            delete_permission
        )

        admin_group.permissions.add(
            add_permission,
            change_permission,
            delete_permission
        )

        self.course = Course.objects.create(
            title="Python Fundamentals",
            description="Learn Python programming from the beginning.",
            instructor=self.instructor
        )

    def test_instructor_can_create_course(self):
        self.client.login(
            username="instructor1",
            password="testpass123"
        )

        response = self.client.post(
            reverse("create_course"),
            {
                "title": "Django Fundamentals",
                "description": "Learn Django web development from scratch.",
                "level": "beginner",
                "price": "0.00",

                "materials-TOTAL_FORMS": "2",
                "materials-INITIAL_FORMS": "0",
                "materials-MIN_NUM_FORMS": "0",
                "materials-MAX_NUM_FORMS": "1000",
            }
        )

        self.assertEqual(response.status_code, 302)

        course = Course.objects.get(title="Django Fundamentals")
        self.assertEqual(course.instructor, self.instructor)

    def test_instructor_cannot_edit_another_instructors_course(self):
        self.client.login(
            username="instructor2",
            password="testpass123"
        )

        response = self.client.get(
            reverse("edit_course", args=[self.course.id])
        )

        self.assertEqual(response.status_code, 403)

    def test_admin_can_edit_any_course(self):
        self.client.login(
            username="admin1",
            password="testpass123"
        )

        response = self.client.get(
            reverse("edit_course", args=[self.course.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_instructor_can_delete_own_course(self):
        self.client.login(
            username="instructor1",
            password="testpass123"
        )

        response = self.client.post(
            reverse("delete_course", args=[self.course.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Course.objects.filter(id=self.course.id).exists()
        )

    def test_instructor_cannot_delete_another_instructors_course(self):
        self.client.login(
            username="instructor2",
            password="testpass123"
        )

        response = self.client.post(
            reverse("delete_course", args=[self.course.id])
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(
            Course.objects.filter(id=self.course.id).exists()
        )
