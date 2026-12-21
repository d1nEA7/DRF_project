from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from lms.models import Course, Lesson

User = get_user_model()


class CourseAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="test@example.com", password="pass123"
        )
        self.course = Course.objects.create(name="Test Course", description="Desc")

    def test_list_courses(self):
        response = self.client.get("/lms/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_course(self):
        self.client.force_authenticate(self.user)
        data = {"name": "New Course", "description": "New Desc"}
        response = self.client.post("/lms/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
