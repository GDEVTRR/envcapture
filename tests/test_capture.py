from unittest import TestCase

from envcapture.capture import capture_environment


class CaptureEnvironmentTests(TestCase):
    def test_manifest_contains_platform_and_package_managers(self):
        manifest = capture_environment()
        self.assertIn("platform", manifest)
        self.assertIn("node", manifest)
        self.assertIn("python", manifest)
        self.assertIn("shell", manifest)

    def test_manifest_never_includes_environment_secrets(self):
        manifest = capture_environment({"GH_TOKEN": "ghp_secret", "PUBLIC_NAME": "GDEVTRR"})
        serialized = repr(manifest)
        self.assertNotIn("ghp_secret", serialized)


if __name__ == "__main__":
    import unittest
    unittest.main()
