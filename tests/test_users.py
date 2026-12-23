import sqlite3

from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


def make_database():
    conn = sqlite3.connect(":memory:")   # temporary, so app.db is not touched
    create_user_table(conn)
    return conn


def test_register_new_user():
    conn = make_database()
    ok, message = register_user(conn, "sam", "password123")
    assert ok


def test_short_password_is_rejected():
    conn = make_database()
    ok, message = register_user(conn, "sam", "short")
    assert not ok


def test_duplicate_username_is_rejected():
    conn = make_database()
    register_user(conn, "sam", "password123")
    ok, message = register_user(conn, "SAM", "password456")
    assert not ok


def test_correct_password_logs_in():
    conn = make_database()
    register_user(conn, "sam", "password123")
    ok, message = login_user(conn, "sam", "password123")
    assert ok


def test_wrong_password_is_rejected():
    conn = make_database()
    register_user(conn, "sam", "password123")
    ok, message = login_user(conn, "sam", "wrongpassword")
    assert not ok


def test_password_is_not_stored_as_plain_text():
    conn = make_database()
    register_user(conn, "sam", "password123")
    user = get_user(conn, "sam")
    assert user[2] != "password123"