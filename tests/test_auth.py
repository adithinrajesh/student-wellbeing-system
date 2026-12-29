# tests/test_auth.py
# Unit tests for password hashing and login

import hashlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import auth, database  # noqa: E402


def test_hash_password_is_salted_and_verifiable():
    first = auth.hash_password("secret123")
    second = auth.hash_password("secret123")

    assert first != second  # random salt
    assert "secret123" not in first
    assert auth.verify_password("secret123", first)
    assert not auth.verify_password("wrong", first)


def test_verify_password_accepts_legacy_sha256_hashes():
    legacy = hashlib.sha256(b"admin123").hexdigest()

    assert auth.verify_password("admin123", legacy)
    assert not auth.verify_password("admin124", legacy)


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    original = database.get_connection
    monkeypatch.setattr(auth, "get_connection", lambda: original(db_path))
    database.init_db(db_path)
    return db_path


def test_default_users_can_log_in(test_db):
    user = auth.authenticate_user("admin", "admin123")

    assert user is not None
    assert user["role"] == auth.ROLE_ADMIN
    assert auth.authenticate_user("leader", "leader123")["role"] == auth.ROLE_COURSE_LEADER
    assert auth.authenticate_user("admin", "wrong") is None
