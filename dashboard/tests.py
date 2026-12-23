
from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse

from courses.models import Course
from enrollments.models import Enrollment


class DashboardTests(TestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin1",
            password="testpass123"
        )

        self.instructor = User.objects.create_user(
            username="instructor1",
            password="testpass123"
        )

        self.student = User.objects.create_user(
            username="student1",
            password="testpass123"
        )

        for username, group_name in [
            (self.admin, "Admin"),
            (self.instructor, "Instructor"),
            (self.student, "Student"),
        ]:
            group, _ = Group.objects.get_or_create(name=group_name)
            username.groups.add(group)

        self.course = Course.objects.create(
            title="Python Fundamentals",
            description="Learn Python programming from the beginning.",
            instructor=self.instructor
        )

    def test_admin_redirects_to_admin_dashboard(self):
        self.client.login(username="admin1", password="testpass123")

        response = self.client.get(reverse("dashboard_home"))

        self.assertRedirects(response, reverse("admin_dashboard"))

    def test_instructor_redirects_to_instructor_dashboard(self):
        self.client.login(username="instructor1", password="testpass123")

        response = self.client.get(reverse("dashboard_home"))

        self.assertRedirects(response, reverse("instructor_dashboard"))

    def test_student_redirects_to_student_dashboard(self):
        self.client.login(username="student1", password="testpass123")

        response = self.client.get(reverse("dashboard_home"))

        self.assertRedirects(response, reverse("student_dashboard"))

    def test_admin_can_access_admin_dashboard(self):
        self.client.login(username="admin1", password="testpass123")

        response = self.client.get(reverse("admin_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_courses"], 1)

    def test_instructor_sees_only_own_courses(self):
        other = User.objects.create_user(username="other", password="testpass123")

        Course.objects.create(
            title="Django Fundamentals",
            description="Learn Django web development from the beginning.",
            instructor=other
        )

        self.client.login(username="instructor1", password="testpass123")

        response = self.client.get(reverse("instructor_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["my_courses"]), 1)

    def test_student_sees_only_active_enrollments(self):
        Enrollment.objects.create(
            student=self.student,
            course=self.course,
            status="active"
        )

        self.client.login(username="student1", password="testpass123")

        response = self.client.get(reverse("student_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["enrollments"]), 1)

    def test_student_cannot_access_admin_dashboard(self):
        self.client.login(username="student1", password="testpass123")

        response = self.client.get(reverse("admin_dashboard"))

        self.assertEqual(response.status_code, 302)
