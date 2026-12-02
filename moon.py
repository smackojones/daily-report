from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import ephem


def _utc_datetime(now: datetime) -> datetime:
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    return now.astimezone(timezone.utc).replace(tzinfo=None)


def moon_phase_emoji(now: datetime) -> str:
    moon = ephem.Moon(_utc_datetime(now))
    illumination = moon.phase
    waxing = moon.elong > 0

    if illumination < 1:
        return "🌑"
    if illumination > 99:
        return "🌕"
    if 45 <= illumination <= 55:
        return "🌓" if waxing else "🌗"
    if waxing:
        return "🌒" if illumination < 50 else "🌔"
    return "🌖" if illumination > 50 else "🌘"


def full_moon_summary(now: datetime, report_timezone: ZoneInfo) -> str:
    utc_now = _utc_datetime(now)
    local_now = now.astimezone(report_timezone)

    previous_moon = ephem.Date(ephem.previous_full_moon(utc_now)).datetime()
    next_moon = ephem.Date(ephem.next_full_moon(utc_now)).datetime()
    previous_local = previous_moon.replace(tzinfo=timezone.utc).astimezone(
        report_timezone
    )
    next_local = next_moon.replace(tzinfo=timezone.utc).astimezone(report_timezone)

    if previous_local.date() == local_now.date():
        return f"Full moon is today at {previous_local:%H:%M %Z}."
    if next_local.date() == local_now.date():
        return f"Full moon is today at {next_local:%H:%M %Z}."

    days_until = (next_local.date() - local_now.date()).days
    day_word = "day" if days_until == 1 else "days"
    return (
        f"Next full moon is in {days_until} {day_word} "
        f"({next_local:%a %d %b, %H:%M %Z})."
    )
