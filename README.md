# EnvCapture

EnvCapture is an open-source CLI that emits a small, privacy-conscious developer environment manifest.

This first MVP reports platform and tool versions only. It does not restore or reproduce an environment.

## Current MVP

- Detects operating system and architecture
- Reports Node.js and Python versions when available
- Records only the Python executable basename (never the local path)
- Records shell names only from a small allowlist, never raw shell paths
- Never serializes arbitrary environment variables
- Emits machine-readable JSON

## Install

```powershell
python -m pip install -e .
```

## Usage

```powershell
envcapture --pretty
```

Capture is intentionally read-only and never uploads data. Review generated JSON before sharing it.

## Development

```powershell
python -m unittest discover -s tests -v
```
