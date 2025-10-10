# Entity Governance App

This repository contains a Flask-based web application that helps track business entities, owners, licenses, permits and compliance filings for your companies. The app uses a SQLite database via SQLAlchemy and provides simple forms and dashboards to manage data.

## Features

- Track businesses with details such as name, entity type, registration number, address, status, and date formed.
- Record owners, their ownership percentages, contact information, titles, and service periods.
- Manage licenses and permits, including issuing authority, jurisdiction, license numbers, issue and expiration dates, and notes.
- Log compliance filings (e.g. tax and information reports) with due dates, status, jurisdiction and notes.
- Simple dashboard listing all businesses and providing access to add new businesses.
- Individual business pages to view details and add owners, licenses and filings.
- Uses Bootstrap for basic styling.

## Setup

1. Clone the repository and navigate into it:
   ```bash
   git clone https://github.com/Pcnaid-Dev/entity-governance-app.git
   cd entity-governance-app
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Initialize the database (using Flask-Migrate):
   ```bash
   flask db init
   flask db migrate -m "initial migration"
   flask db upgrade
   ```
4. Run the development server:
   ```bash
   python main.py
   ```

Navigate to `http://localhost:5000` in your browser to use the application.

## Deployment

For production deployment, consider using a production-ready WSGI server such as Gunicorn or uWSGI behind a reverse proxy (e.g. Nginx). Update the `SQLALCHEMY_DATABASE_URI` in `main.py` to point to your production database.

## GitHub Actions

This repository includes GitHub Actions workflows for:
- Running Python unit tests and linting on the backend (`ci-backend.yml`).
- Building and testing the React frontend (`ci-frontend.yml`).
- Performing a CodeQL security analysis (`codeql-analysis.yml`).

---

Feel free to customize and extend this project according to your needs!
