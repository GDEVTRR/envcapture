import os
import platform
import shutil
import subprocess
import sys
from typing import Any, Mapping, Optional


_SECRET_MARKERS = ("TOKEN", "SECRET", "PASSWORD", "KEY", "CREDENTIAL", "COOKIE")


def _tool_version(command: str) -> Optional[str]:
    if shutil.which(command) is None:
        return None
    try:
        output = subprocess.run(
            [command, "--version"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
        rendered = (output.stdout or output.stderr).strip()
        return rendered.splitlines()[0] if rendered else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def capture_environment(environment: Optional[Mapping[str, str]] = None) -> dict[str, Any]:
    source = environment if environment is not None else os.environ
    public_environment = {
        key: value
        for key, value in source.items()
        if not any(marker in key.upper() for marker in _SECRET_MARKERS)
        and key.upper() not in {"GH_AUTH_TOKEN", "GITHUB_TOKEN", "NPM_TOKEN"}
    }

    return {
        "schema_version": 1,
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": sys.version.split()[0],
        },
        "node": {"version": _tool_version("node")},
        "python": {"executable": sys.executable, "version": sys.version.split()[0]},
        "shell": {
            "comspec": public_environment.get("COMSPEC"),
            "shell": public_environment.get("SHELL"),
        },
    }
