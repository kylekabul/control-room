import os
from datetime import datetime
from fastapi import APIRouter, Request, Depends
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv

from app.services.calendar_service import get_oauth_flow, fetch_upcoming_events
from app.services.google_credentials import get_google_credentials
from app.services.calendar_sync import upsert_calendar_events

from app.db.session import get_db
from app.db.models.user import User

load_dotenv()

router = APIRouter()


@router.get("/auth")
def calendar_auth():
    flow = get_oauth_flow()

    auth_url, _ = flow.authorization_url(
        access_type="offline",
        prompt="consent",
        include_granted_scopes="true",
    )

    return RedirectResponse(auth_url)


@router.get("/callback")
def calendar_callback(request: Request, db=Depends(get_db)):
    flow = get_oauth_flow()
    flow.fetch_token(authorization_response=str(request.url))

    credentials = flow.credentials

    # Single-user system (for now)
    user = db.query(User).first()
    if not user:
        user = User(email="primary@local.dev")
        db.add(user)

    user.google_refresh_token = credentials.refresh_token
    user.google_token_updated_at = datetime.utcnow()

    db.commit()

    return {"status": "google tokens stored"}


@router.post("/sync")
def sync_calendar(db=Depends(get_db)):
    credentials = get_google_credentials()

    events = fetch_upcoming_events(credentials, max_results=50)

    result = upsert_calendar_events(db, events)

    return result
