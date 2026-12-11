
import os
import getpass
import bcrypt

from app import create_app
from app.database import get_db


app = create_app()


def create_admin():

    username = input("Username admin: ").strip()
    password = getpass.getpass("Password admin: ")

    if not username or len(password) < 8:
        print("Username wajib diisi dan password minimal 8 karakter.")
        return

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    with app.app_context():
        db = get_db()

        try:
            db.execute(
                """
                INSERT INTO admins (username, password_hash)
                VALUES (?, ?)
                """,
                (username, password_hash)
            )

            db.commit()

            print("Admin berhasil dibuat.")

        except Exception as error:
            db.rollback()
            print("Gagal membuat admin:", error)

        finally:
            db.close()


if __name__ == "__main__":
    create_admin()

