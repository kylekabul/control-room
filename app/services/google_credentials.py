import os
from google.oauth2.credentials import Credentials
from app.db.session import SessionLocal
from app.db.models.user import User


def get_google_credentials():
    db = SessionLocal()

    user = db.query(User).first()
    if not user or not user.google_refresh_token:
        raise Exception("No Google refresh token stored")

    credentials = Credentials(
        token=None,  # access token will auto-refresh
        refresh_token=user.google_refresh_token,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        scopes=["https://www.googleapis.com/auth/calendar.readonly"],
    )

    return credentials

