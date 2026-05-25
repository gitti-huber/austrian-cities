import re


def year_to_int(value: str | None) -> int | None:
    """Convert a year-like string such as '1633 (?)' to an integer."""
    if value is None:
        return None

    value = value.strip()
    if not value:
        return None

    match = re.search(r"\d{3,4}", value)
    if match:
        return int(match.group())

    return None