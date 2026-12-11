import pytest
from datetime import datetime, timedelta
from decimal import Decimal
# from app.database import get_db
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
def test_create_event_requires_authentication(client):
    response = client.post(
        "/api/events",
        json={}
    )

    assert response.status_code == 401
def test_create_event_rejects_regular_user(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    user = User(
        username="normaluser",
        email="normal@example.com",
        hashed_password="hashed_password",
        role="user"
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            "/api/events",
            json={},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 403

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_create_event_allows_admin(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="adminuser",
        email="admin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    try:
        db.add(admin)
        db.commit()
        db.refresh(admin)

        token = create_access_token({"sub": str(admin.id)})

        response = client.post(
            "/api/events",
           json={
    "event_code": "ADMIN101",
    "name": "Admin Test Event",
    "venue": "Hyderabad",
    "category": "Technology",
    "event_datetime": "2030-05-20T10:00:00",
    "ticket_price": 500,
    "seats_available": 100
},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 201
        assert response.json()["event_code"] == "ADMIN101"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_can_create_and_store_event(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="eventadmin",
        email="eventadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    try:
        db.add(admin)
        db.commit()
        db.refresh(admin)

        token = create_access_token({"sub": str(admin.id)})

        event_data = {
            "event_code": "EVT100",
            "name": "Python Conference",
            "venue": "Hyderabad",
            "category": "Technology",
            "event_datetime": (
                datetime.now() + timedelta(days=5)
            ).isoformat(),
            "ticket_price": 500.00,
            "seats_available": 100
        }

        response = client.post(
            "/api/events",
            json=event_data,
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 201

        saved_event = db.query(Event).filter(
            Event.event_code == "EVT100"
        ).first()

        assert saved_event is not None
        assert saved_event.name == "Python Conference"
        assert saved_event.seats_available == 100

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_create_event_rejects_duplicate_event_code(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="duplicateadmin",
        email="duplicateadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    try:
        db.add(admin)
        db.commit()
        db.refresh(admin)

        token = create_access_token({"sub": str(admin.id)})
        headers = {"Authorization": f"Bearer {token}"}

        event_data = {
            "event_code": "DUP101",
            "name": "Duplicate Test Event",
            "venue": "Hyderabad",
            "category": "Technology",
            "event_datetime": "2030-05-20T10:00:00",
            "ticket_price": 500,
            "seats_available": 100
        }

        first_response = client.post(
            "/api/events",
            json=event_data,
            headers=headers
        )

        second_response = client.post(
            "/api/events",
            json=event_data,
            headers=headers
        )

        assert first_response.status_code == 201
        assert second_response.status_code == 409

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_create_event_rejects_past_event(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="pastadmin",
        email="pastadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    try:
        db.add(admin)
        db.commit()
        db.refresh(admin)

        token = create_access_token({"sub": str(admin.id)})

        response = client.post(
            "/api/events",
            json={
                "event_code": "PAST101",
                "name": "Past Event",
                "venue": "Hyderabad",
                "category": "Technology",
                "event_datetime": "2020-01-01T10:00:00",
                "ticket_price": 500,
                "seats_available": 100
            },
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 400

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_search_events_by_name(client):
    from datetime import datetime, timedelta
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="SEARCH101",
        name="Python Developer Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    try:
        db.add(event)
        db.commit()

        response = client.get(
            "/api/events/search",
            params={"name": "Python"}
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "SEARCH101"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_search_events_by_category(client):
    from datetime import datetime, timedelta
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="SEARCH102",
        name="Annual Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    try:
        db.add(event)
        db.commit()

        response = client.get(
            "/api/events/search",
            params={"category": "Technology"}
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "SEARCH102"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_search_events_by_venue(client):
    from datetime import datetime, timedelta
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    event = Event(
        event_code="SEARCH103",
        name="Developer Meetup",
        venue="Hyderabad Convention Center",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    try:
        db.add(event)
        db.commit()

        response = client.get(
            "/api/events/search",
            params={"venue": "Hyderabad"}
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "SEARCH103"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_update_event_requires_authentication(client):
    response = client.put(
        "/api/events/1",
        json={"name": "Updated Event"}
    )

    assert response.status_code == 401
def test_update_event_rejects_regular_user(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    user = User(
        username="updateuser",
        email="updateuser@example.com",
        hashed_password="hashed_password",
        role="user"
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

        token = create_access_token({"sub": str(user.id)})

        response = client.put(
            "/api/events/1",
            json={"name": "Updated Event"},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 403

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_can_update_event(client):
    from datetime import datetime, timedelta
    from app.models import User, Event
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="updateadmin",
        email="updateadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    event = Event(
        event_code="UPDATE101",
        name="Original Event",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    try:
        db.add_all([admin, event])
        db.commit()
        db.refresh(admin)
        db.refresh(event)

        token = create_access_token({"sub": str(admin.id)})

        response = client.put(
            f"/api/events/{event.id}",
            json={"name": "Updated Event"},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        assert response.json()["name"] == "Updated Event"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_delete_event_requires_authentication(client):
    response = client.delete("/api/events/1")

    assert response.status_code == 401
def test_delete_event_rejects_regular_user(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    user = User(
        username="deleteuser",
        email="deleteuser@example.com",
        hashed_password="hashed_password",
        role="user"
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

        token = create_access_token({"sub": str(user.id)})

        response = client.delete(
            "/api/events/1",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 403

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_can_delete_event(client):
    from datetime import datetime, timedelta
    from app.models import User, Event
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="deleteadmin",
        email="deleteadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    event = Event(
        event_code="DELETE101",
        name="Event to Delete",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    try:
        db.add_all([admin, event])
        db.commit()
        db.refresh(admin)
        db.refresh(event)

        event_id = event.id
        token = create_access_token({"sub": str(admin.id)})

        response = client.delete(
            f"/api/events/{event_id}",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200

        deleted_event = db.query(Event).filter(
            Event.id == event_id
        ).first()

        assert deleted_event is None

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_can_add_seats_to_event(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="seatadmin",
        email="seatadmin@example.com",
        hashed_password="hashed-password",
        role="admin"
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)

    event = Event(
        event_code="SEAT101",
        name="Python Conference",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500.00,
        seats_available=50
    )
    db.add(event)
    db.commit()
    db.refresh(event)

    token = create_access_token({"sub": str(admin.id)})

    response = client.post(
        f"/api/events/{event.id}/add-seats",
        json={"seats_to_add": 20},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200

    db.refresh(event)
    assert event.seats_available == 70

    try:
        next(db_generator)
    except StopIteration:
        pass
def test_add_seats_requires_authentication(client):
    response = client.post(
        "/api/events/{event.id}/add-seats",
        json={}
    )
def test_add_seats_rejects_regular_user(client):
    from datetime import datetime, timedelta
    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="normaluser",
            email="normal@example.com",
            hashed_password="hashed_password",
            role="user"
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="USERSEAT101",
            name="Test Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=50
        )

        db.add(event)
        db.commit()
        db.refresh(event)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/events/{event.id}/add-seats",
            json={"seats_to_add": 10},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 403

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_search_events_by_date_range(client):
    from datetime import datetime, timedelta
    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    today = datetime.now()

    events = [
        Event(
            event_code="DATE101",
            name="Early Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=today + timedelta(days=10),
            ticket_price=500,
            seats_available=100
        ),
        Event(
            event_code="DATE102",
            name="Middle Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=today + timedelta(days=20),
            ticket_price=500,
            seats_available=100
        ),
        Event(
            event_code="DATE103",
            name="Late Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=today + timedelta(days=30),
            ticket_price=500,
            seats_available=100
        )
    ]

    try:
        db.add_all(events)
        db.commit()

        response = client.get(
            "/api/events/search",
            params={
                "start_date": (
                    today + timedelta(days=15)
                ).isoformat(),
                "end_date": (
                    today + timedelta(days=25)
                ).isoformat()
            }
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "DATE102"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_search_events_by_price_range(client):
    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    events = [
        Event(
            event_code="PRICE101",
            name="Low Price Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=10),
            ticket_price=100,
            seats_available=100
        ),
        Event(
            event_code="PRICE102",
            name="Mid Price Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=20),
            ticket_price=500,
            seats_available=100
        ),
        Event(
            event_code="PRICE103",
            name="High Price Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=1000,
            seats_available=100
        )
    ]

    try:
        db.add_all(events)
        db.commit()

        response = client.get(
            "/api/events/search",
            params={
                "min_price": 200,
                "max_price": 800
            }
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["event_code"] == "PRICE102"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_add_seats_schema_accepts_assessment_seats_field():
    from app.schemas.add_seats import AddSeats

    seats = AddSeats(seats=20)

    assert seats.seats_to_add == 20
def test_search_events_rejects_invalid_date_range(client):
    from datetime import datetime, timedelta

    today = datetime.now()

    response = client.get(
        "/api/events/search",
        params={
            "start_date": (
                today + timedelta(days=20)
            ).isoformat(),
            "end_date": (
                today + timedelta(days=10)
            ).isoformat()
        }
    )

    assert response.status_code == 422
def test_search_events_rejects_invalid_price_range(client):
    response = client.get(
        "/api/events/search",
        params={
            "min_price": 900,
            "max_price": 200
        }
    )

    assert response.status_code == 422
def test_add_seats_rejects_zero_seats(client):
    from datetime import datetime, timedelta
    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        admin = User(
            username="zeroseatadmin",
            email="zeroseatadmin@example.com",
            hashed_password="hashed-password",
            role="admin"
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)

        event = Event(
            event_code="ZEROSEAT101",
            name="Test Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=50
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        token = create_access_token({"sub": str(admin.id)})

        response = client.post(
            f"/api/events/{event.id}/add-seats",
            json={"seats_to_add": 0},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 422

        db.refresh(event)
        assert event.seats_available == 50

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_cannot_delete_event_with_existing_bookings(client):
    from datetime import datetime, timedelta
    from app.database import get_db
    from app.models import User, Event, Booking
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        admin = User(
            username="bookingdeleteadmin",
            email="bookingdeleteadmin@example.com",
            hashed_password="hashed-password",
            role="admin"
        )
        user = User(
            username="bookinguser",
            email="bookinguser@example.com",
            hashed_password="hashed-password",
            role="user"
        )

        db.add_all([admin, user])
        db.commit()
        db.refresh(admin)
        db.refresh(user)

        event = Event(
            event_code="BOOKDELETE101",
            name="Booked Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500,
            seats_available=48
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=user.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1000,
            status="confirmed"
        )
        db.add(booking)
        db.commit()

        token = create_access_token({"sub": str(admin.id)})

        response = client.delete(
            f"/api/events/{event.id}",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 409

        assert db.query(Event).filter(
            Event.id == event.id
        ).first() is not None

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_admin_cannot_update_event_with_duplicate_event_code(client):
    from datetime import datetime, timedelta
    from app.models import User, Event
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="duplicateupdateadmin",
        email="duplicateupdateadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    event1 = Event(
        event_code="UPDATE201",
        name="First Event",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=30),
        ticket_price=500,
        seats_available=100
    )

    event2 = Event(
        event_code="UPDATE202",
        name="Second Event",
        venue="Hyderabad",
        category="Technology",
        event_datetime=datetime.now() + timedelta(days=40),
        ticket_price=600,
        seats_available=100
    )

    try:
        db.add_all([admin, event1, event2])
        db.commit()
        db.refresh(admin)
        db.refresh(event1)
        db.refresh(event2)

        token = create_access_token({"sub": str(admin.id)})

        response = client.put(
            f"/api/events/{event1.id}",
            json={"event_code": "UPDATE202"},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 409
        assert response.json()["detail"] == "Event code already exists"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_create_event_rejects_empty_name(client):
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    admin = User(
        username="emptynameadmin",
        email="emptynameadmin@example.com",
        hashed_password="hashed_password",
        role="admin"
    )

    try:
        db.add(admin)
        db.commit()
        db.refresh(admin)

        token = create_access_token({"sub": str(admin.id)})

        response = client.post(
            "/api/events",
            json={
                "event_code": "EMPTY001",
                "name": "   ",
                "venue": "Hyderabad",
                "category": "Technology",
                "event_datetime": "2030-05-20T10:00:00",
                "ticket_price": 500,
                "seats_available": 100
            },
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 422

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass