from datetime import datetime, time
from zoneinfo import ZoneInfo

from discord_bot import send_dm
from hockey import get_nhl_games
from moon import full_moon_summary, moon_phase_emoji

REPORT_TIMEZONE = ZoneInfo("Europe/Berlin")
EARLIEST_GAME_TIME = time(12, 0)
REPORT_RULE = "────────────────────────"


def build_report(now: datetime | None = None) -> str:
    if now is None:
        now = datetime.now(REPORT_TIMEZONE)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")

    local_now = now.astimezone(REPORT_TIMEZONE)
    games = get_nhl_games(
        local_now.date(),
        REPORT_TIMEZONE,
        EARLIEST_GAME_TIME,
    )

    lines = [
        REPORT_RULE,
        f"# Daily Report | {local_now:%A, %d %B %Y}",
        "",
        f"## 🏒 NHL Games | {EARLIEST_GAME_TIME:%H:%M}-23:59 "
        f"{REPORT_TIMEZONE.key}",
    ]
    if games:
        lines.extend(f"- {game}" for game in games)
    else:
        lines.append("No NHL games start in this time window today.")

    lines.extend(
        [
            "",
            f"## Moon Phase: {moon_phase_emoji(local_now)}",
            full_moon_summary(local_now, REPORT_TIMEZONE),
        ]
    )
    lines.extend(["", REPORT_RULE])
    return "\n".join(lines)


def main() -> None:
    report = build_report()
    print(report)
    send_dm(report)
    print("Discord DM sent.")


if __name__ == "__main__":
    main()
