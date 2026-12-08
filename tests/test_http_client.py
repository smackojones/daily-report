import unittest
from unittest.mock import Mock, patch

import requests

from http_client import get_json


class GetJsonTests(unittest.TestCase):
    @patch("http_client.time_module.sleep")
    @patch("http_client.requests.get")
    def test_retries_connection_error_then_returns_json(
        self,
        get_request: Mock,
        sleep: Mock,
    ) -> None:
        response = Mock()
        response.json.return_value = {"ok": True}
        get_request.side_effect = [
            requests.ConnectionError("temporary DNS failure"),
            response,
        ]

        result = get_json("https://example.test/data")

        self.assertEqual(result, {"ok": True})
        self.assertEqual(get_request.call_count, 2)
        sleep.assert_called_once_with(1)

    @patch("http_client.time_module.sleep")
    @patch("http_client.requests.get", side_effect=requests.ConnectionError("offline"))
    def test_raises_after_maximum_attempts(
        self,
        get_request: Mock,
        sleep: Mock,
    ) -> None:
        with self.assertRaisesRegex(requests.ConnectionError, "offline"):
            get_json("https://example.test/data")

        self.assertEqual(get_request.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2])

    @patch("http_client.time_module.sleep")
    @patch("http_client.requests.get")
    def test_does_not_retry_client_http_errors(
        self,
        get_request: Mock,
        sleep: Mock,
    ) -> None:
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError("not found")
        get_request.return_value = response

        with self.assertRaisesRegex(requests.HTTPError, "not found"):
            get_json("https://example.test/missing")

        get_request.assert_called_once()
        sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()
