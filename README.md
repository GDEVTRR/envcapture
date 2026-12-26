# EnvCapture

EnvCapture is an open-source CLI that captures a privacy-safe, portable snapshot of a developer environment.

## Current MVP

- Detects operating system and architecture
- Reports Node.js and Python versions when available
- Records shell and Python executable context
- Excludes environment variables whose names suggest secrets or credentials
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
