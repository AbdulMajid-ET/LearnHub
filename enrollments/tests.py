
from django.test import TestCase
from django.contrib.auth.models import User
from courses.models import Course
from .models import Enrollment
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse
from django.db import IntegrityError, transaction
from courses.models import Course
from .models import Enrollment

class EnrollmentModelTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username="student1",
            password="testpass123"
        )

        self.instructor = User.objects.create_user(
            username="instructor1",
            password="testpass123"
        )

        self.course = Course.objects.create(
            title="Python Fundamentals",
            description="Learn Python basics",
            instructor=self.instructor
        )

    def test_student_can_enroll_in_course(self):
        enrollment = Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

        self.assertEqual(enrollment.student, self.student)
        self.assertEqual(enrollment.course, self.course)
        self.assertEqual(enrollment.status, "active")

    def test_duplicate_enrollment_is_prevented(self):
        Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Enrollment.objects.create(
                    student=self.student,
                    course=self.course
                )

        self.assertEqual(Enrollment.objects.count(), 1)



class EnrollmentViewTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username="student1",
            password="testpass123"
        )

        self.instructor = User.objects.create_user(
            username="instructor1",
            password="testpass123"
        )

        student_group, _ = Group.objects.get_or_create(
            name="Student"
        )

        self.student.groups.add(student_group)

        self.course = Course.objects.create(
            title="Python Fundamentals",
            description="Learn Python basics",
            instructor=self.instructor
        )

        self.url = reverse(
            "enroll_course",
            args=[self.course.id]
        )

    def test_student_can_enroll_using_post(self):
        self.client.login(
            username="student1",
            password="testpass123"
        )

        response = self.client.post(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Enrollment.objects.filter(
                student=self.student,
                course=self.course
            ).exists()
        )

    def test_duplicate_enrollment_does_not_create_another_record(self):
        self.client.login(
            username="student1",
            password="testpass123"
        )

        self.client.post(self.url)
        self.client.post(self.url)

        self.assertEqual(Enrollment.objects.count(), 1)

    def test_non_student_cannot_enroll(self):
        self.client.login(
            username="instructor1",
            password="testpass123"
        )

        response = self.client.post(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Enrollment.objects.count(), 0)

    def test_get_request_is_rejected(self):
        self.client.login(
            username="student1",
            password="testpass123"
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 405)
        self.assertEqual(Enrollment.objects.count(), 0)
