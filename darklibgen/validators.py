"""Input validation and parsing utilities."""


def parse_numeric_lines(text: str) -> list[int]:
    """Parse multi-line text into a sorted list of positive integers.

    Args:
        text: Multi-line text where each line contains an integer value.

    Returns:
        Sorted list of positive integers from non-empty lines.

    Raises:
        ValueError: If a line contains invalid input or no valid values exist.
    """
    values: list[int] = []

    for line_number, line in enumerate(text.strip().split('\n'), 1):
        stripped = line.strip()

        if not stripped:
            continue

        try:
            value = int(stripped)
            if value <= 0:
                raise ValueError(f"Line {line_number}: value must be positive, got {value}")
            values.append(value)
        except ValueError as e:
            if "positive" in str(e):
                raise
            raise ValueError(f"Line {line_number}: invalid integer '{stripped}'") from None

    if not values:
        raise ValueError("At least one value is required")

    return sorted(values)
