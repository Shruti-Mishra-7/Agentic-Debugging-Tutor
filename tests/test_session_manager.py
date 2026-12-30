import time
import pytest

from app.session_manager import (
    DebugSession,
    sessions,
    create_session,
    get_session,
    remove_session,
    cleanup_expired_sessions
)


@pytest.fixture(autouse=True)
def clear_sessions():
    sessions.clear()
    yield
    sessions.clear()


def test_create_session():
    session = create_session("101", "print(x)", "NameError", {"hint_1": "Check x"})

    assert session.session_id == "101"
    assert get_session("101") is session


def test_get_nonexistent_session():
    assert get_session("999") is None


def test_remove_session():
    create_session("101", "print(x)", "NameError", {})

    remove_session("101")

    assert get_session("101") is None


def test_remove_nonexistent_session():
    remove_session("999")

    assert sessions == {}


def test_session_not_expired():
    session = DebugSession("101", "print(x)", "NameError", {})

    assert session.is_expired() is False


def test_session_expired():
    session = DebugSession("101", "print(x)", "NameError", {})
    session.timestamp = time.time() - 1801

    assert session.is_expired() is True


def test_update_activity():
    session = DebugSession("101", "print(x)", "NameError", {})
    old_timestamp = session.timestamp

    time.sleep(0.01)
    session.update_activity()

    assert session.timestamp > old_timestamp


def test_cleanup_expired_sessions():
    active = create_session("101", "print(x)", "NameError", {})
    expired = create_session("102", "print(y)", "NameError", {})

    expired.timestamp = time.time() - 1801

    cleanup_expired_sessions()

    assert get_session("101") is active
    assert get_session("102") is None