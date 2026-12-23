
from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse

from .models import UserProfile
from .forms import RegisterForm


class RegistrationTests(TestCase):

    def test_valid_registration(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newstudent",
                "email": "student@example.com",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            }
        )

        self.assertRedirects(response, reverse("login"))
        self.assertTrue(
            User.objects.filter(username="newstudent").exists()
        )

    def test_password_mismatch_is_rejected(self):
        form = RegisterForm(data={
            "username": "newstudent",
            "email": "student@example.com",
            "password1": "StrongPass123!",
            "password2": "DifferentPass123!",
        })

        self.assertFalse(form.is_valid())

    def test_user_profile_is_created_automatically(self):
        user = User.objects.create_user(
            username="profileuser",
            password="testpass123"
        )

        self.assertTrue(
            UserProfile.objects.filter(user=user).exists()
        )

    def test_duplicate_profile_is_not_created(self):
        user = User.objects.create_user(
            username="profileuser",
            password="testpass123"
        )

        UserProfile.objects.get_or_create(user=user)

        self.assertEqual(
            UserProfile.objects.filter(user=user).count(),
            1
        )


class AccountDashboardTests(TestCase):

    def test_student_cannot_access_admin_dashboard(self):
        user = User.objects.create_user(
            username="student1",
            password="testpass123"
        )

        group, _ = Group.objects.get_or_create(name="Student")
        user.groups.add(group)

        self.client.login(
            username="student1",
            password="testpass123"
        )

        response = self.client.get(
            reverse("admin_dashboard")
        )

        self.assertEqual(response.status_code, 302)
