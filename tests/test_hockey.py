import unittest
from datetime import date, time
from unittest.mock import Mock, patch
from zoneinfo import ZoneInfo

from hockey import get_nhl_games


class GetNhlGamesTests(unittest.TestCase):
    @patch(
        "hockey.get_json",
        return_value={
            "gameWeek": [
                {
                    "date": "2026-12-08",
                    "games": [
                        {
                            "startTimeUTC": "2026-12-08T18:30:00Z",
                            "awayTeam": {
                                "placeName": {"default": "Away"},
                                "commonName": {"default": "Team"},
                            },
                            "homeTeam": {
                                "placeName": {"default": "Home"},
                                "commonName": {"default": "Team"},
                            },
                        }
                    ],
                }
            ]
        },
    )
    def test_fetches_and_formats_games(self, get_json: Mock) -> None:
        games = get_nhl_games(
            date(2026, 12, 8),
            ZoneInfo("Europe/Berlin"),
            time(12, 0),
        )

        get_json.assert_called_once_with(
            "https://api-web.nhle.com/v1/schedule/2026-12-08"
        )
        self.assertEqual(games, ["19:30 - Away Team at Home Team"])


if __name__ == "__main__":
    unittest.main()
