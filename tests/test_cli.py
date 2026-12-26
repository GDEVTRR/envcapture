from unittest import TestCase

from envcapture.cli import main


class CliTests(TestCase):
    def test_help_text_describes_capture(self):
        with self.assertRaises(SystemExit) as raised:
            main(["--help"])
        self.assertEqual(raised.exception.code, 0)


if __name__ == "__main__":
    import unittest
    unittest.main()
