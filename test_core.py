import unittest, time
from core import create_hs256_jwt, inspect_jwt

class TestJwtInspector(unittest.TestCase):
    def test_sign_and_verify(self):
        tok = create_hs256_jwt({"sub": "42", "exp": int(time.time()) + 600}, "0123456789abcdef0123456789")
        res = inspect_jwt(tok, "0123456789abcdef0123456789")
        self.assertTrue(res["signature_valid"])
        self.assertFalse(res["expired"])
        self.assertEqual(res["warnings"], [])

if __name__ == "__main__":
    unittest.main()
