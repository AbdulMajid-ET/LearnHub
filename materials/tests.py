
from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse

from courses.models import Course
from enrollments.models import Enrollment
from .models import LearningMaterial


class CourseMaterialsTests(TestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username="instructor1",
            password="testpass123"
        )

        self.student = User.objects.create_user(
            username="student1",
            password="testpass123"
        )

        self.other_student = User.objects.create_user(
            username="student2",
            password="testpass123"
        )

        self.admin = User.objects.create_user(
            username="admin1",
            password="testpass123"
        )

        for user, role in [
            (self.instructor, "Instructor"),
            (self.student, "Student"),
            (self.other_student, "Student"),
            (self.admin, "Admin"),
        ]:
            group, _ = Group.objects.get_or_create(name=role)
            user.groups.add(group)

        self.course = Course.objects.create(
            title="Python Fundamentals",
            description="Learn Python programming from the beginning.",
            instructor=self.instructor
        )

        self.material = LearningMaterial.objects.create(
            course=self.course,
            title="Python Documentation",
            material_type="link",
            resource_url="https://docs.python.org/3/"
        )

        self.url = reverse(
            "course_materials",
            args=[self.course.id]
        )

    def test_enrolled_student_can_access_materials(self):
        Enrollment.objects.create(
            student=self.student,
            course=self.course,
            status="active"
        )

        self.client.login(username="student1", password="testpass123")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Documentation")

    def test_non_enrolled_student_cannot_access_materials(self):
        self.client.login(username="student2", password="testpass123")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 403)

    def test_cancelled_enrollment_cannot_access_materials(self):
        Enrollment.objects.create(
            student=self.student,
            course=self.course,
            status="cancelled"
        )

        self.client.login(username="student1", password="testpass123")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 403)

    def test_course_instructor_can_access_materials(self):
        self.client.login(username="instructor1", password="testpass123")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

    def test_admin_can_access_materials(self):
        self.client.login(username="admin1", password="testpass123")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
