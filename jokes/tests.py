import json
from django.test import TestCase
from django.urls import reverse


class RandomJokeViewTest(TestCase):
    def test_joke_endpoint_returns_200(self):
        response = self.client.get('/joke/')
        self.assertEqual(response.status_code, 200)

    def test_joke_response_has_setup_and_punchline(self):
        response = self.client.get('/joke/')
        data = json.loads(response.content)
        self.assertIn('setup', data)
        self.assertIn('punchline', data)

    def test_joke_fields_are_strings(self):
        response = self.client.get('/joke/')
        data = json.loads(response.content)
        self.assertIsInstance(data['setup'], str)
        self.assertIsInstance(data['punchline'], str)
