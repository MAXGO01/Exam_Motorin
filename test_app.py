import unittest
from app import fibonacci, app

class TestFibonacci(unittest.TestCase):
    def test_base_cases(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)

    def test_positive_numbers(self):
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(5), 5)
        self.assertEqual(fibonacci(10), 55)

    def test_negative_raises_exception(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)
        with self.assertRaises(ValueError):
            fibonacci(-10)

    def test_web_endpoint(self):
        client = app.test_client()
        resp = client.get("/?n=7&format=json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()["fibonacci"], 13)

        err_resp = client.get("/?n=-3&format=json")
        self.assertEqual(err_resp.status_code, 400)

if __name__ == "__main__":
    unittest.main()