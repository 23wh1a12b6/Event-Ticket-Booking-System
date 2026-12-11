
from app.database import DATABASE_URL


def test_database_uses_persistent_sqlite_file():
    assert DATABASE_URL.startswith("sqlite:///")
    assert ":memory:" not in DATABASE_URL
    assert DATABASE_URL.endswith("event_booking.db")
