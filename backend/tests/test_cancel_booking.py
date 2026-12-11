def test_cancel_booking_requires_authentication(client):
    response = client.post("/api/bookings/1/cancel")

    assert response.status_code == 401
def test_user_can_cancel_own_booking(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="canceluser",
            email="canceluser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="CANCEL101",
            name="Python Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=48
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=user.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1000.00,
            status="confirmed"
        )
        db.add(booking)
        db.commit()
        db.refresh(booking)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/bookings/{booking.id}/cancel",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        assert response.json()["status"] == "cancelled"

        db.refresh(event)
        db.refresh(booking)

        assert event.seats_available == 50
        assert booking.status == "cancelled"

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_user_cannot_cancel_another_users_booking(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        owner = User(
            username="bookingowner",
            email="bookingowner@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        another_user = User(
            username="otheruser",
            email="otheruser@example.com",
            hashed_password="hashed-password",
            role="user"
        )

        db.add_all([owner, another_user])
        db.commit()
        db.refresh(owner)
        db.refresh(another_user)

        event = Event(
            event_code="CANCEL102",
            name="Java Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=48
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=owner.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1000.00,
            status="confirmed"
        )
        db.add(booking)
        db.commit()
        db.refresh(booking)

        token = create_access_token({"sub": str(another_user.id)})

        response = client.post(
            f"/api/bookings/{booking.id}/cancel",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 403

        db.refresh(event)
        db.refresh(booking)

        assert booking.status == "confirmed"
        assert event.seats_available == 48

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_booking_cannot_be_cancelled_twice(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="doublecancel",
            email="doublecancel@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="CANCEL103",
            name="Python Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=500.00,
            seats_available=48
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=user.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1000.00,
            status="confirmed"
        )
        db.add(booking)
        db.commit()
        db.refresh(booking)

        token = create_access_token({"sub": str(user.id)})
        headers = {"Authorization": f"Bearer {token}"}

        first_response = client.post(
            f"/api/bookings/{booking.id}/cancel",
            headers=headers
        )

        second_response = client.post(
            f"/api/bookings/{booking.id}/cancel",
            headers=headers
        )

        assert first_response.status_code == 200
        assert second_response.status_code == 400
        assert second_response.json()["detail"] == "Booking is already cancelled"

        db.refresh(event)
        assert event.seats_available == 50

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_booking_cannot_be_cancelled_after_event_starts(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="pastcancel",
            email="pastcancel@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="CANCEL104",
            name="Python Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() - timedelta(days=1),
            ticket_price=500.00,
            seats_available=48
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=user.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1000.00,
            status="confirmed"
        )
        db.add(booking)
        db.commit()
        db.refresh(booking)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            f"/api/bookings/{booking.id}/cancel",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Cannot cancel booking after event has started"

        db.refresh(event)
        db.refresh(booking)

        assert booking.status == "confirmed"
        assert event.seats_available == 48

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_cancel_nonexistent_booking_returns_404(client):
    from app.database import get_db
    from app.models import User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="missingbooking",
            email="missingbooking@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        token = create_access_token({"sub": str(user.id)})

        response = client.post(
            "/api/bookings/99999/cancel",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 404

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass