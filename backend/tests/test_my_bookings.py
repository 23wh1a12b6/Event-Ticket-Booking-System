def test_my_bookings_requires_authentication(client):
    response = client.get("/api/bookings/me")

    assert response.status_code == 401
def test_user_can_view_own_bookings(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user = User(
            username="mybookinguser",
            email="mybookinguser@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        event = Event(
            event_code="MYBOOK101",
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

        token = create_access_token({"sub": str(user.id)})

        response = client.get(
            "/api/bookings/me",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        assert len(response.json()) == 1
        assert response.json()[0]["ticket_count"] == 2
        assert float(response.json()[0]["total_price"]) == 1000.00

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass
def test_user_cannot_see_other_users_bookings(client):
    from datetime import datetime, timedelta

    from app.database import get_db
    from app.models import Booking, Event, User
    from app.services.security import create_access_token

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)

    try:
        user1 = User(
            username="owner",
            email="owner@example.com",
            hashed_password="hashed-password",
            role="user"
        )
        user2 = User(
            username="anotheruser",
            email="anotheruser@example.com",
            hashed_password="hashed-password",
            role="user"
        )

        db.add_all([user1, user2])
        db.commit()
        db.refresh(user1)
        db.refresh(user2)

        event = Event(
            event_code="MYBOOK102",
            name="Java Conference",
            venue="Hyderabad",
            category="Technology",
            event_datetime=datetime.now() + timedelta(days=30),
            ticket_price=600.00,
            seats_available=20
        )
        db.add(event)
        db.commit()
        db.refresh(event)

        booking = Booking(
            user_id=user1.id,
            event_id=event.id,
            ticket_count=2,
            total_price=1200.00,
            status="confirmed"
        )
        db.add(booking)
        db.commit()

        token = create_access_token({"sub": str(user2.id)})

        response = client.get(
            "/api/bookings/me",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        assert response.json() == []

    finally:
        try:
            next(db_generator)
        except StopIteration:
            pass