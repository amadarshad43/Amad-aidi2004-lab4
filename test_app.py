import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Amad")echo         self.assertIn("Amad", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Amad")echo         self.assertIn("Amad", result)

if __name__ == "__main__":
    unittest.main()
