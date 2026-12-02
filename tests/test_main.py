import unittest
from datetime import date, datetime, time
from unittest.mock import patch
from zoneinfo import ZoneInfo

import main


class BuildReportTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = datetime(
            2026,
            12,
            1,
            10,
            tzinfo=ZoneInfo("Europe/Berlin"),
        )

    def test_build_report_combines_games_and_moon_summary(self) -> None:
        games = ["18:30 - Away Team at Home Team"]
        with (
            patch("main.get_nhl_games", return_value=games) as get_games,
            patch("main.moon_phase_emoji", return_value="🌔"),
            patch("main.full_moon_summary", return_value="Next full moon in 3 days."),
        ):
            report = main.build_report(self.now)

        get_games.assert_called_once_with(
            date(2026, 12, 1),
            main.REPORT_TIMEZONE,
            time(12, 0),
        )
        self.assertIn("18:30 - Away Team at Home Team", report)
        self.assertIn("## Moon Phase: 🌔", report)
        self.assertIn("Next full moon in 3 days.", report)

    def test_build_report_notes_when_no_games_match(self) -> None:
        with (
            patch("main.get_nhl_games", return_value=[]),
            patch("main.moon_phase_emoji", return_value="🌑"),
            patch("main.full_moon_summary", return_value="Full moon in 14 days."),
        ):
            report = main.build_report(self.now)

        self.assertIn("No NHL games start in this time window today.", report)
        self.assertIn("Full moon in 14 days.", report)

    def test_build_report_rejects_naive_datetime(self) -> None:
        with patch("main.get_nhl_games") as get_games:
            with self.assertRaisesRegex(ValueError, "timezone-aware"):
                main.build_report(datetime(2026, 12, 1, 10))

        get_games.assert_not_called()


if __name__ == "__main__":
    unittest.main()
