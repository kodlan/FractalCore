# FractalCore

A cross-platform fractal explorer written in Python.

## Requirements

- Python 3.13
- [uv](https://docs.astral.sh/uv/) — used to manage the virtual environment

## Setup

Create the project virtual environment (a local `.venv/` folder):

```bash
uv venv --python 3.13
```

## Activating the environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

To leave the environment, run `deactivate`.

Alternatively, with `uv` you can run commands inside the environment without
activating it:

```bash
uv run python --version
```

> Dependency management will be added in a later step.
