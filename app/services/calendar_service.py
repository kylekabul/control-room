import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Allow OAuth over http for LOCAL development
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


def get_oauth_flow():
    return Flow.from_client_config(
        {
            "web": {
                "client_id": os.getenv("GOOGLE_CLIENT_ID"),
                "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [
                    "http://localhost:8000/calendar/callback"
                ],
            }
        },
        scopes=SCOPES,
        redirect_uri="http://localhost:8000/calendar/callback",
    )


def fetch_upcoming_events(credentials, max_results=10):
    service = build("calendar", "v3", credentials=credentials)

    events_result = (
        service.events()
        .list(
            calendarId="primary",
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    return events_result.get("items", [])
