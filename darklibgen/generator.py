"""Script generation logic for SharpCap dark library sequences."""

from darklibgen.constants import DEFAULT_FRAMES, COOL_RATE, COOL_TOLERANCE


def generate_sequence(times: list[int], gains: list[int], temperature: int) -> str:
    """Generate a SharpCap dark library sequence script.

    Args:
        times: List of exposure times in seconds.
        gains: List of gain values.
        temperature: Temperature in Celsius (negative value).

    Returns:
        Complete SharpCap script as a string with proper formatting.
    """
    lines: list[str] = ["SEQUENCE"]

    for gain in gains:
        for time in times:
            lines.append(f"    COOL DOWN TO {temperature} RATE {COOL_RATE} TOLERANCE {COOL_TOLERANCE}")
            lines.append(f"    SET EXPOSURE TO {time}")
            lines.append(f"    SET GAIN TO {gain}")
            lines.append(f"    CREATE MASTER DARK FROM {DEFAULT_FRAMES} FRAMES")

    lines.append("END SEQUENCE")

    return '\n'.join(lines)
