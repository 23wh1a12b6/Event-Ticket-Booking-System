def test_booking_requires_authentication(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        event = Event(
            event_code="BOOK101",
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

        response = client.post(
            f"/api/events/{event.id}/book",
            json={"ticket_count": 2}
        )

        assert response.status_code == 401

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_authenticated_user_can_book_tickets(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="bookuser",
            email="bookuser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="BOOK102",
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

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/events/{event.id}/book",
            json={"ticket_count": 2},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 201
        assert response.json()["ticket_count"] == 2
        assert float(response.json()["total_price"]) == 1000.00

        db.refresh(event)
        assert event.seats_available == 48

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_booking_rejects_insufficient_seats(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="seatuser",
            email="seatuser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="BOOK103",
            name="Python Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=2
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/events/{event.id}/book",
            json={"ticket_count": 3},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Not enough seats available"

        db.refresh(event)
        assert event.seats_available == 2

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_booking_rejects_zero_tickets(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="zerobookuser",
            email="zerobookuser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="ZERO101",
            name="Test Event",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500,
            seats_available=50
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/events/{event.id}/book",
            json={"ticket_count": 0},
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

    assert response.status_code == 422
def test_booking_schema_accepts_assessment_tickets_field():
    from app.schemas.booking import BookingCreate

    booking = BookingCreate(tickets=2)

    assert booking.ticket_count == 2
def test_booking_nonexistent_event_returns_404(client):
    from app.database import get_db
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="missingeventuser",
            email="missingeventuser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            "/api/events/99999/book",
            json={"ticket_count": 2},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 404

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass