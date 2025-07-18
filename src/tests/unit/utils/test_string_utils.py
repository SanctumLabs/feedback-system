import unittest
import pytest
from faker import Faker
from app.utils.string_utils import decode_url_string

fake = Faker()


@pytest.mark.unit
class StringUtilsTestCases:

    def test_correctly_decodes_url_encoded_string(self):
        """Test that a URL encoded string is correctly decoded to string"""
        tests = [
            {
                "encoded": "Yarabalabu%40173",
                "expected": "Yarabalabu@173",
            },
            {
                "encoded": "hello%20world%21",
                "expected": "hello world!",
            },
            {
                "encoded": "%7B%40%7D",
                "expected": "{@}",
            },
        ]

        for encoded, expected in tests:
            actual = decode_url_string(encoded)
            self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
