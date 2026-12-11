from getpass import getpass

from app.database import SessionLocal
from app.models import User
from app.services.security import hash_password


def create_admin():
    db = SessionLocal()

    try:
        email = input("Enter admin email: ").strip().lower()

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:
            print("User not found. Register this account first.")
            return

        if user.role == "admin":
            print("This account is already an admin.")
            return

        confirmation = input(
            f"Promote {email} to admin? (yes/no): "
        ).strip().lower()

        if confirmation != "yes":
            print("Admin setup cancelled.")
            return

        user.role = "admin"
        db.commit()

        print(f"{email} is now an admin.")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()