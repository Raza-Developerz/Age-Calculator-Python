import runpy
from datetime import datetime
from unittest.mock import patch

import pytest


@pytest.mark.parametrize("today, expected", [
    (datetime(2025, 2, 27), "28 February - 1 days left"),
    (datetime(2025, 2, 28), "28 February - 0 days left"),
    (datetime(2027, 3, 1), "29 February - 365 days left"),
    (datetime(2028, 3, 1), "28 February - 364 days left"),
])
def test_leap_day_birthday(today, expected, capsys):
    class Clock(datetime):
        @classmethod
        def today(cls):
            return today

    with patch("builtins.input", return_value="29-02-2024"), patch("datetime.datetime", Clock):
        runpy.run_path("age_calculator.py")
    assert expected in capsys.readouterr().out
