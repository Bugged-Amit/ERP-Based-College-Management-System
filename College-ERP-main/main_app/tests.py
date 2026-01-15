from django.test import TestCase, Client
from django.urls import reverse

class ProjectTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_login_page_status(self):
        """
        Verify that the login page loads correctly (HTTP 200).
        This ensures the application is reachable.
        """
        response = self.client.get(reverse('login_page'))
        self.assertEqual(response.status_code, 200)

    def test_unauthorized_access(self):
        """
        Verify that a student dashboard redirects to login
        if the user is not authenticated.
        """
        response = self.client.get(reverse('student_home'))
        # Should redirect (302) to login page
        self.assertEqual(response.status_code, 302)