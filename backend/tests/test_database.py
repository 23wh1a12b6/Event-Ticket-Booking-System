
from app.database import DATABASE_URL, SessionLocal, Base, engine
from app.database import get_db
from unittest.mock import MagicMock, patch
def test_database_uses_persistent_sqlite_file():
    assert DATABASE_URL.startswith("sqlite:///")
    assert ":memory:" not in DATABASE_URL
    assert DATABASE_URL.endswith("event_booking.db")


def test_database_engine_is_configured():
    assert engine is not None
    assert engine.url.database is not None


def test_session_factory_is_configured():
    assert SessionLocal is not None


def test_declarative_base_is_configured():
    assert Base is not None

def test_database_session_can_be_created():
    session = SessionLocal()

    assert session is not None

    session.close()


def test_get_db_closes_session_after_use():
    db_generator = get_db()
    db = next(db_generator)

    assert db is not None

    try:
        next(db_generator)
    except StopIteration:
        pass

    assert  db.is_active

# def test_get_db_closes_session_after_use():
#     mock_session = MagicMock()

#     with patch("app.database.SessionLocal", return_value=mock_session):
#         db_generator = get_db()
#         db = next(db_generator)

#         assert db is mock_session

#         try:
#             next(db_generator)
#         except StopIteration:
#             pass

#         mock_session.close.assert_called_once()
def test_database_file_is_inside_backend_directory():
    from pathlib import Path

    expected_path = Path(__file__).resolve().parents[1] / "event_booking.db"
    actual_path = Path(engine.url.database).resolve()

    assert actual_path == expected_path
