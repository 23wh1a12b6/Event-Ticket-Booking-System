import pytest
from datetime import datetime, timedelta
from decimal import Decimal

from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Event
def test_get_events_returns_empty_list(client):
    response = client.get("/api/events")

    assert response.status_code == 200
    assert response.json() == []
def test_get_events_returns_existing_events(client):
    from datetime import datetime, timedelta
    from decimal import Decimal

    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="EVT001",
        name="Tech Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=10),
        ticket_price=Decimal("500.00"),
        seats_available=100
    )

    db.add(event)
    db.commit()

    try:
        response = client.get("/api/events")

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "EVT001"
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_event_code_must_be_unique(client):
    from datetime import datetime, timedelta
    from decimal import Decimal

    from sqlalchemy.exc import IntegrityError

    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event_datetime = datetime.now() + timedelta(days=10)

    first_event = Event(
        event_code="EVT001",
        name="Tech Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=event_datetime,
        ticket_price=Decimal("500.00"),
        seats_available=100
    )

    second_event = Event(
        event_code="EVT001",
        name="Music Festival",
        venue="Hyderabad",
        category="Music",
        event_datetime=event_datetime,
        ticket_price=Decimal("750.00"),
        seats_available=200
    )

    try:
        db.add(first_event)
        db.commit()

        db.add(second_event)

        with pytest.raises(IntegrityError):
            db.commit()

        db.rollback()
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_event_requires_at_least_one_seat(client):
    

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="EVT002",
        name="Music Festival",
        venue="Hyderabad",
        category="Music",
        event_datetime=datetime.now() + timedelta(days=10),
        ticket_price=Decimal("500.00"),
        seats_available=0
    )

    try:
        db.add(event)

        with pytest.raises(IntegrityError):
            db.commit()

        db.rollback()
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_event_ticket_price_cannot_be_negative(client):
    from datetime import datetime, timedelta
    from decimal import Decimal

    from sqlalchemy.exc import IntegrityError

    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="EVT003",
        name="Music Festival",
        venue="Hyderabad",
        category="Music",
        event_datetime=datetime.now() + timedelta(days=10),
        ticket_price=Decimal("-100.00"),
        seats_available=50
    )

    try:
        db.add(event)

        with pytest.raises(IntegrityError):
            db.commit()

        db.rollback()
    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_get_events_excludes_past_events(client):
    from datetime import datetime, timedelta
    from decimal import Decimal

    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    past_event = Event(
        event_code="EVT004",
        name="Past Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() - timedelta(days=2),
        ticket_price=Decimal("500.00"),
        seats_available=50
    )

    upcoming_event = Event(
        event_code="EVT005",
        name="Upcoming Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=5),
        ticket_price=Decimal("500.00"),
        seats_available=50
    )

    try:
        db.add_all([past_event, upcoming_event])
        db.commit()

        response = client.get("/api/events")

        assert response.status_code == 200
        event_codes = [
            event["event_code"] for event in response.json()
        ]

        assert "EVT004" not in event_codes
        assert "EVT005" in event_codes

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass