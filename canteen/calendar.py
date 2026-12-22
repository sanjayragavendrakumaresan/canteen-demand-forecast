"""Working days and day types for one academic year. Dates are approximate assumptions."""
import pandas as pd
from .config import START, END

FESTIVALS = {
    "2025-08-15": "independence_day", "2025-08-27": "vinayagar_chaturthi",
    "2025-10-01": "ayudha_pooja", "2025-10-20": "deepavali", "2025-12-25": "christmas",
    "2026-01-15": "pongal", "2026-01-16": "mattu_pongal", "2026-01-26": "republic_day",
    "2026-04-14": "tamil_new_year", "2026-05-01": "may_day",
}
EXAMS = [("2025-11-10", "2025-11-29"), ("2026-04-20", "2026-05-09")]
BREAKS = [("2025-12-01", "2025-12-14"), ("2026-05-11", "2026-05-31")]
EVENTS = ["2025-09-19", "2026-02-20", "2026-02-21", "2026-03-13"]


def _within(day, ranges):
    return any(pd.Timestamp(a) <= day <= pd.Timestamp(b) for a, b in ranges)


def build_calendar():
    holidays = {pd.Timestamp(d) for d in FESTIVALS}
    events = {pd.Timestamp(d) for d in EVENTS}
    rows = []
    for day in pd.date_range(START, END):
        if day.dayofweek == 6 or day in holidays:
            continue
        near = [n for d, n in FESTIVALS.items() if abs((pd.Timestamp(d) - day).days) == 1]
        tomorrow = day + pd.Timedelta(days=1)
        if _within(day, BREAKS):
            kind = "semester_break"
        elif _within(day, EXAMS):
            kind = "exam"
        elif day in events:
            kind = "event"
        elif tomorrow in holidays:
            kind = "pre_holiday"
        else:
            kind = "regular"
        rows.append((day, day.day_name(), day.month, kind, near[0] if near else "none"))
    return pd.DataFrame(rows, columns=["date", "day_of_week", "month", "day_type", "festival_near"])
