# AGENTS.md

## Project overview
This repository contains a Flask-based web application that helps track business entities, owners, licenses, permits and compliance filings. It uses Python 3.11, Flask, SQLAlchemy, and Flask‑WTF. Data is stored locally using SQLite for development. The application defines models, forms, routes, and templates in a single `main.py` file.

## Setup commands
- Create a virtual environment and activate it: `python -m venv .venv && source .venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Initialise and migrate the database: `flask db init && flask db migrate && flask db upgrade`
- Run the development server: `python main.py`

## Build and test commands
- Lint the code using flake8: `flake8 .`
- Run tests with pytest: `pytest -q`
- The CI workflows in `.github/workflows/` show how linting and tests run on pushes and pull requests.

## Code style guidelines
- Follow PEP 8 coding conventions.
- Use single quotes for string literals unless the string contains a single quote.
- Use type hints for function signatures where practical.
- Organise functions and classes in a logical order and keep them concise.

## Testing instructions
- Place tests inside a `tests/` directory alongside the project root.
- Use pytest fixtures to set up and tear down test data.
- Ensure each new feature is accompanied by a unit test.
- Run `pytest` and `flake8` locally before pushing changes.

## PR guidelines
- Write clear, descriptive commit messages and PR titles (e.g., `[feature] Add owner detail view`).
- Make sure the branch builds cleanly and passes all tests.
- Describe any database migrations or environment changes in the PR description.

## Security considerations
- Validate all form inputs to prevent SQL injection or CSRF; Flask‑WTF enables CSRF protection by default.
- Do not commit secrets or sensitive data into the repository. Use environment variables for any secret keys or database credentials.

## Deployment tips
- For production, use a production WSGI server such as Gunicorn or uWSGI.
- Configure the application to use a persistent database (e.g., PostgreSQL) instead of the default SQLite.
- Set `FLASK_ENV=production` and generate a unique `SECRET_KEY` via an environment variable.
