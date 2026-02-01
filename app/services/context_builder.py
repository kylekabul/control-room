from datetime import datetime, timedelta
from app.db.session import SessionLocal
from app.db.models.calendar_event import CalendarEvent


def build_day_context(day: datetime):
    db = SessionLocal()

    start = day.replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=1)

    events = (
        db.query(CalendarEvent)
        .filter(CalendarEvent.start_time >= start)
        .filter(CalendarEvent.start_time < end)
        .filter(CalendarEvent.is_spam == False)
        .all()
    )

    total_weight = sum(e.cognitive_weight for e in events)

    return {
        "date": start.date().isoformat(),
        "event_count": len(events),
        "total_weight": total_weight,
        "overloaded": total_weight >= 10,
    }

