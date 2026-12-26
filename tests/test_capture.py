from pathlib import Path
from sys import executable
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

    def test_manifest_redacts_python_executable_directory(self):
        manifest = capture_environment({})
        self.assertEqual(manifest["python"]["executable"], Path(executable).name)

    def test_manifest_reports_shell_names_without_paths(self):
        manifest = capture_environment(
            {
                "SHELL": "/home/alice/.local/bin/bash",
                "COMSPEC": r"C:\\Users\\Alice\\cmd.exe",
            }
        )
        self.assertEqual(manifest["shell"], {"comspec": "cmd.exe", "shell": "bash"})

    def test_manifest_does_not_echo_arbitrary_shell_environment_values(self):
        manifest = capture_environment({"SHELL": "ghp_shell_secret"})
        self.assertNotIn("ghp_shell_secret", repr(manifest))


if __name__ == "__main__":
    import unittest
    unittest.main()
