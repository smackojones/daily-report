from datetime import date, datetime, time
from zoneinfo import ZoneInfo

import requests

NHL_SCHEDULE_URL = "https://api-web.nhle.com/v1/schedule"


def get_nhl_games(
    game_date: date,
    report_timezone: ZoneInfo,
    earliest_start_time: time,
) -> list[str]:
    response = requests.get(
        f"{NHL_SCHEDULE_URL}/{game_date.isoformat()}",
        timeout=15,
    )
    response.raise_for_status()
    schedule = response.json()

    schedule_day = next(
        (
            day
            for day in schedule["gameWeek"]
            if day["date"] == game_date.isoformat()
        ),
        None,
    )
    if schedule_day is None:
        raise ValueError(f"NHL schedule did not include {game_date.isoformat()}")

    games: list[str] = []
    for game in schedule_day["games"]:
        start_utc = datetime.fromisoformat(
            game["startTimeUTC"].replace("Z", "+00:00")
        )
        local_start = start_utc.astimezone(report_timezone)
        if (
            local_start.date() != game_date
            or local_start.time() < earliest_start_time
        ):
            continue

        away = game["awayTeam"]
        home = game["homeTeam"]
        away_name = f"{away['placeName']['default']} {away['commonName']['default']}"
        home_name = f"{home['placeName']['default']} {home['commonName']['default']}"
        games.append(f"{local_start:%H:%M} - {away_name} at {home_name}")

    return games
