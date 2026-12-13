"""Cycling rainbow theme for Netron.

This is the shared colour engine behind the boot intro and the live UI banner.
`paint()` walks a block of text character by character and gives every glyph a
position on a hue gradient that keeps drifting forward, so the rainbow cycles
for as long as the program runs.
"""

import math
import re
import time

Reset = "\033[0m"

# How many full hue turns the theme makes per second.
SPEED = 0.14

# How much the hue shifts per row, producing a diagonal rather than flat band.
ROW_SHIFT = 2.4

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
_START = time.monotonic()


def _hsv_to_rgb(hue: float, sat: float, val: float) -> tuple[int, int, int]:
    hue %= 1.0
    sector = int(hue * 6.0)
    frac = hue * 6.0 - sector
    p = val * (1.0 - sat)
    q = val * (1.0 - frac * sat)
    t = val * (1.0 - (1.0 - frac) * sat)
    r, g, b = [
        (val, t, p),
        (q, val, p),
        (p, val, t),
        (p, q, val),
        (t, p, val),
        (val, p, q),
    ][sector % 6]
    return int(r * 255), int(g * 255), int(b * 255)


def phase(now: float | None = None) -> float:
    """Current hue offset of the theme, in turns."""
    if now is None:
        now = time.monotonic()
    return (now - _START) * SPEED


def paint(
    text: str,
    phase_offset: float | None = None,
    spread: float | None = None,
    saturation: float = 0.95,
    value: float = 1.0,
) -> str:
    """Return `text` repainted with the cycling rainbow gradient.

    Existing ANSI colour codes are stripped first, so this can safely be
    applied to the banners and logo blocks that are already styled white.
    """
    plain = _ANSI_RE.sub("", text)
    lines = plain.split("\n")
    width = spread or max((len(line.rstrip()) for line in lines), default=1)
    width = max(1, width)
    offset = phase() if phase_offset is None else phase_offset

    painted = []
    for row, line in enumerate(lines):
        chars = []
        for col, char in enumerate(line):
            if char == " ":
                chars.append(char)
                continue
            hue = offset + (col + row * ROW_SHIFT) / width
            r, g, b = _hsv_to_rgb(hue, saturation, value)
            chars.append(f"\033[38;2;{r};{g};{b}m{char}")
        chars.append(Reset)
        painted.append("".join(chars))
    return "\n".join(painted) + Reset


def accent(text: str, phase_offset: float | None = None) -> str:
    """Paint a short string (prompt, label) with the same cycling gradient."""
    return paint(text, phase_offset=phase_offset)


# Friendly aliases, so callers can pick whichever reads best.
rainbow = paint
colorize = paint
apply = paint


def gradient(text: str, phase_offset: float | None = None) -> str:
    """Alias for paint(), kept for readability in theme-aware callers."""
    return paint(text, phase_offset=phase_offset)
