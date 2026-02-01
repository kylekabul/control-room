from datetime import datetime
from sqlalchemy.orm import Session

from app.db.models.calendar_event import CalendarEvent


def upsert_calendar_events(db: Session, events: list[dict]):
    created = 0
    updated = 0
    skipped = 0

    now = datetime.utcnow()

    for event in events:
        external_id = event.get("id")
        start = event.get("start", {}).get("dateTime")
        end = event.get("end", {}).get("dateTime")

        if not external_id or not start or not end:
            skipped += 1
            continue

        existing = (
            db.query(CalendarEvent)
            .filter(CalendarEvent.external_id == external_id)
            .first()
        )

        if existing:
            existing.summary = event.get("summary")
            existing.start_time = start
            existing.end_time = end
            existing.timezone = event.get("start", {}).get("timeZone")
            existing.last_seen_at = now
            updated += 1
        else:
            db.add(
                CalendarEvent(
                    external_id=external_id,
                    summary=event.get("summary"),
                    start_time=start,
                    end_time=end,
                    timezone=event.get("start", {}).get("timeZone"),
                    owned_by_user=False,
                    source="google",
                    last_seen_at=now,
                )
            )
            created += 1

    db.commit()

    return {
        "created": created,
        "updated": updated,
        "skipped": skipped,
    }

