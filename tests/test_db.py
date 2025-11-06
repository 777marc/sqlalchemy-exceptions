import os
import pytest
from db import DatabaseConnector


def test_sqlite_memory_connect_success():
    db_url = 'sqlite+pysqlite:///:memory:'
    conn = DatabaseConnector(db_url)
    res = conn.test_connection()
    assert res['success'] is True
    assert 'message' in res


def test_invalid_url_returns_error():
    db_url = 'invalid+driver://'
    conn = DatabaseConnector(db_url)
    res = conn.test_connection()
    assert res['success'] is False
    # Error should be a structured object with type and message
    assert 'error' in res and isinstance(res['error'], dict)
    assert 'type' in res['error'] and 'message' in res['error']
