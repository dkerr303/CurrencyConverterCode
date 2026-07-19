import unittest
from app import app

class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_valid_conversion(self):
        response = self.client.post("/", data={
            "amount": "100",
            "from_currency": "USD",
            "to_currency": "GBP"
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"79", response.data)

    def test_invalid_input(self):
        response = self.client.post("/", data={
            "amount": "abc",
            "from_currency": "USD",
            "to_currency": "GBP"
        })
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()