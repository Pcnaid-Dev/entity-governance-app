# Repository overview
This project is a Flask-based web application to manage and track business entities, owners, licenses, filings, and reminders. It uses Python 3.11, Flask, Flask‑SQLAlchemy for ORM, Flask‑Migrate for migrations, Flask‑WTF & WTForms for forms, and Bootstrap 5 for UI. All server code, models, forms, and HTML templates are defined in a single `main.py` file. Data is stored in a SQLite database during development.

## Folder structure
- `main.py`: Defines SQLAlchemy models (`Business`, `Owner`, `License`, `Filing`), WTForms forms, Jinja2 templates, and Flask routes.
- `requirements.txt`: Lists Python dependencies.
- `.github/workflows/`: Contains GitHub Actions workflows for backend linting/testing, frontend builds, and CodeQL security scanning.
- `AGENTS.md`: Provides agent-specific guidance (build/test commands, style guidelines).

## Tools and libraries
- Flask 3.x, Flask‑SQLAlchemy, Flask‑Migrate, Flask‑WTF, WTForms.
- SQLAlchemy ORM.
- Bootstrap (loaded via CDN).
- Python 3.11.

## Coding conventions
- Follow PEP 8 style guidelines.
- Use single quotes for strings unless nested quotes require otherwise.
- Keep functions short and purposeful; prefer descriptive names.
- Add type hints where practical.
- Use Jinja2 templating conventions for HTML inside `main.py`.

## Development guidelines
- Create and activate a virtual environment.
- Install dependencies using `pip install -r requirements.txt`.
- Initialise database migrations with `flask db init`, then run `flask db migrate` and `flask db upgrade` when models change.
- Run the app locally with `python main.py` which starts the server on port 5000.
- When adding models or forms, update associated routes and templates.
- Use `flake8` to lint and `pytest` to test (tests directory to be added).

## Notes for Copilot
- Avoid generating new frameworks or splitting the single-file structure unless explicitly requested; the project intentionally keeps everything in `main.py`.
- Use Flask‑SQLAlchemy relationships to maintain integrity between models.
- When generating code for this project, ensure new dependencies are added to `requirements.txt` and imported appropriately.
