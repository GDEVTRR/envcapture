import os
import platform
import re
import shutil
import subprocess
import sys
from typing import Any, Mapping, Optional


_ALLOWED_SHELLS = {
    "bash", "bash.exe", "zsh", "zsh.exe", "fish", "fish.exe", "sh", "sh.exe",
    "dash", "dash.exe", "cmd", "cmd.exe", "powershell", "powershell.exe",
    "pwsh", "pwsh.exe", "nu", "nu.exe", "tcsh", "ksh", "csh",
}


def _basename(value: Optional[str]) -> Optional[str]:
    if not value:
        return None
    return re.split(r"[\\/]", value.rstrip("\\/"))[-1]


def _safe_shell_name(value: Optional[str]) -> Optional[str]:
    name = _basename(value)
    if name and name.lower() in _ALLOWED_SHELLS:
        return name.lower()
    return None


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

    return {
        "schema_version": 1,
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": sys.version.split()[0],
        },
        "node": {"version": _tool_version("node")},
        "python": {"executable": _basename(sys.executable), "version": sys.version.split()[0]},
        "shell": {
            "comspec": _safe_shell_name(source.get("COMSPEC")),
            "shell": _safe_shell_name(source.get("SHELL")),
        },
    }
