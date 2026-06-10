from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from src.creditrisk.models.predictors import (
    predict_interest_rate,
    get_states,
    get_credit_agencies,
    get_loan_purposes
)

class CreditRiskTests(TestCase):
    def setUp(self):
        # Create a test user and log them in
        self.user = User.objects.create_user(username="testuser", password="testpassword")
        self.client = Client()
        self.client.login(username="testuser", password="testpassword")

    def test_predictor_logic(self):
        # Verify dropdown items
        states = get_states()
        agencies = get_credit_agencies()
        purposes = get_loan_purposes()

        self.assertIn("ANDHRA PRADESH", states)
        self.assertIn("government", agencies)
        self.assertNotIn("09", agencies)
        self.assertIn("for housing", purposes)

        # Verify prediction runs and returns a float
        pred = predict_interest_rate("ANDHRA PRADESH", "government", "for housing")
        self.assertIsInstance(pred, float)
        self.assertTrue(pred > 0)

    def test_blog_list_view(self):
        # Get the blog list view
        url = reverse("blog")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        # We have 5 research files in subfolders
        self.assertEqual(response.context["count"], 5)
        articles = [f["name"] for f in response.context["files"]]
        self.assertIn("business/bankfailures.md", articles)
        self.assertIn("tech/cookiecutter.md", articles)

    def test_blog_detail_view(self):
        # Get the detail view for a nested research file
        url = reverse("blog_detail", kwargs={"filename": "business/bankfailures.md"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Bank")

