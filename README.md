# FractalCore

A cross-platform fractal explorer written in Python.

## Requirements

- Python 3.13
- [uv](https://docs.astral.sh/uv/) — used to manage the virtual environment

## Setup

Create the virtual environment and install all dependencies from the lockfile:

```bash
uv sync
```

This creates a local `.venv/` folder and installs the project's dependencies
(including dev dependencies such as `pytest`).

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

## Running the application

```bash
uv run python -m fractalcore.app
```

This opens the FractalCore window (currently a placeholder while the
application is being built up).

## Running tests

```bash
uv run pytest
```

The GUI tests run headless (no window appears) using Qt's `offscreen`
platform.
