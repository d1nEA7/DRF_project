from django.contrib.auth import get_user_model
from django.test import TestCase

User = get_user_model()


class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(email="user@example.com", password="pass123")
        self.assertEqual(user.email, "user@example.com")
        self.assertTrue(user.check_password("pass123"))
        self.assertFalse(user.is_staff)
        self.assertTrue(user.is_active)

    def test_create_superuser(self):
        admin = User.objects.create_superuser(
            email="admin@example.com", password="pass123"
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
