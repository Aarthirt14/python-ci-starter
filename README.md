# Python CI Starter

A small Python calculator project that demonstrates **continuous integration (CI)** with GitHub Actions.

Every push to `main` and every pull request targeting `main` triggers an automated test workflow. The workflow installs Python, installs the project test dependency, and runs the test suite with pytest.

## Project structure

```text
python-ci-starter/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── src/
│   └── calculator.py
├── tests/
│   └── test_calculator.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and run tests:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## What the GitHub Actions workflow does

1. Runs on pushes to `main` and pull requests targeting `main`.
2. Checks out the repository.
3. Sets up Python.
4. Installs dependencies from `requirements.txt`.
5. Runs the test suite.

Open the **Actions** tab in this repository to see each workflow run and its test result.

## Concepts demonstrated

- Unit testing with pytest
- CI workflow triggers
- GitHub-hosted runners
- Dependency installation
- Automated test execution

## Scope

This is an educational CI example, not a production calculator service. The goal is to make the test automation easy to understand and extend.
