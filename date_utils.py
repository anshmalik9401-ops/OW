import random
from datetime import date, timedelta


def random_past_weekday_date(
    today: date | None = None,
    used_dates: set[str] | None = None,
) -> str:
    today = today or date.today()
    candidates = [
        (today - timedelta(days=days_back)).isoformat()
        for days_back in range(1, 61)
        if (today - timedelta(days=days_back)).weekday() != 6
    ]
    available = [
        candidate for candidate in candidates
        if used_dates is None or candidate not in used_dates
    ]
    return random.choice(available or candidates)
