# Python CI Practice — Calculator

A small Python calculator used to demonstrate an automated quality-check pipeline with GitHub Actions.

## What it does

- Adds and subtracts two numbers.
- Handles non-numeric interactive input.
- Includes unit tests for the calculation functions.
- Runs linting and tests on pushes and pull requests targeting `main`.

## CI pipeline

```mermaid
flowchart TD
    A[Push or pull request to main] --> B[GitHub Actions]
    B --> C[Set up Python]
    C --> D[Flake8]
    D --> E[pytest]
    E --> F{Checks pass?}
    F -->|Yes| G[Green check]
    F -->|No| H[Fail the workflow]
```

## Repository layout

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── app.py
├── test_app.py
└── README.md
```

## Run locally

Requires Python 3.12 or a compatible Python 3 release.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install flake8 pytest
python app.py
```

Run checks:

```bash
flake8 app.py test_app.py --count --select=E9,F63,F7,F82 --show-source --statistics
pytest -q
```

## CI pipeline

The workflow in `.github/workflows/ci.yml` runs for pull requests and pushes to `main`. It checks out the repository, sets up Python, runs Flake8 for syntax and undefined-name errors, then executes the test suite with pytest.

The workflow uses read-only repository permissions and does not access cloud credentials or deploy infrastructure.

## Scope and limitations

This is a deliberately small CI demonstration, not a production application. It does not include deployment, cloud infrastructure, containers or a release process.

## Author

Jane Obikwelu
