from __future__ import annotations

from datetime import date
import re


def parse_daily_date(value: str) -> date:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"Expected YYYY-MM-DD date string, got {value!r}")
    return date.fromisoformat(value)
