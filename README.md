Flask + SQLAlchemy DB2 connection example

This small project provides a minimal Flask app and a `DatabaseConnector` wrapper that attempts a connection using SQLAlchemy and captures all SQLAlchemy exceptions.

Files:

- `app.py` - Flask app with `/connect` endpoint. Provide DB URL via `DB_URL` env var or `?db_url=` query param.
- `db.py` - `DatabaseConnector` class that wraps SQLAlchemy engine creation and test connection. Catches `sqlalchemy.exc.SQLAlchemyError` and other exceptions.
- `tests/test_db.py` - pytest tests using SQLite in-memory to validate behavior.

Quick start (create virtualenv first):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
# run the app
$env:DB_URL = 'sqlite+pysqlite:///:memory:'
python app.py
```

To test connecting to DB2 with SQLAlchemy you can install an appropriate dialect/driver such as `ibm-db-sa` and set the DB URL to the appropriate connection string.
