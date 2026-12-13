"""Rainbow intro: the Netron wordmark with a cycling rainbow gradient."""

import shutil
import sys
import time

from Dependencies.Tui.Themes import Rainbow_Theme

Reset = "\033[0m"
BWhite = "\033[97m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CURSOR_HOME = "\033[H"
CLEAR_SCREEN = "\033[2J"

LOGO = [
    "███▄    █ ▓█████▄▄▄█████▓ ██▀███   ▒█████   ███▄    █",
    "██ ▀█   █ ▓█   ▀▓  ██▒ ▓▒▓██ ▒ ██▒▒██▒  ██▒ ██ ▀█   █",
    "▓██  ▀█ ██▒▒███  ▒ ▓██░ ▒░▓██ ░▄█ ▒▒██░  ██▒▓██  ▀█ ██▒",
    "▓██▒  ▐▌██▒▒▓█  ▄░ ▓██▓ ░ ▒██▀▀█▄  ▒██   ██░▓██▒  ▐▌██▒",
    "▒██░   ▓██░░▒████▒ ▒██▒ ░ ░██▓ ▒██▒░ ████▓▒░▒██░   ▓██░",
    "░ ▒░   ▒ ▒ ░░ ▒░ ░ ▒ ░░   ░ ▒▓ ░▒▓░░ ▒░▒░▒░ ░ ▒░   ▒ ▒",
    "░ ░░   ░ ▒░ ░ ░  ░   ░      ░▒ ░ ▒░  ░ ▒ ▒░ ░ ░░   ░ ▒░",
    "   ░   ░ ░    ░    ░        ░░   ░ ░ ░ ░ ▒     ░   ░ ░",
    "         ░    ░  ░           ░         ░ ░           ░",
]

LINUX = [
    "██▓     ██▓ ███▄    █  █    ██ ▒██   ██▒",
    "▓██▒    ▓██▒ ██ ▀█   █  ██  ▓██▒▒▒ █ █ ▒░",
    "▒██░    ▒██▒▓██  ▀█ ██▒▓██  ▒██░░░  █   ░",
    "▒██░    ░██░▓██▒  ▐▌██▒▓▓█  ░██░ ░ █ █ ▒",
    "░██████▒░██░▒██░   ▓██░▒▒█████▓ ▒██▒ ▒██▒",
    "░ ▒░▓  ░░▓  ░ ▒░   ▒ ▒ ░▒▓▒ ▒ ▒ ▒▒ ░ ░▓ ░",
    "░ ░ ▒  ░ ▒ ░░ ░░   ░ ▒░░░▒░ ░ ░ ░░   ░▒ ░",
    "  ░ ░    ▒ ░   ░   ░ ░  ░░░ ░ ░  ░    ░",
    "    ░  ░ ░           ░    ░      ░    ░",
]

LOGO_W = max(len(line) for line in LOGO)

# Kept for the diagnostic command in Commands.py.
Part_1 = BWhite + "\n" + "\n".join(LOGO) + "\n" + Reset
Part_2 = BWhite + "\n" + "\n".join(LINUX) + "\n" + Reset


def render_frame(phase_offset: float) -> str:
    """Render the centered Netron wordmark with the current rainbow phase."""
    term_cols, term_rows = shutil.get_terminal_size(fallback=(80, 24))
    body = Rainbow_Theme.paint("\n".join(LOGO), phase_offset=phase_offset)
    body_lines = body.split("\n")

    pad_left = max(0, (term_cols - LOGO_W) // 2)
    pad_top = max(0, (term_rows - len(body_lines)) // 2)

    lines = [""] * pad_top
    lines.extend(" " * pad_left + line for line in body_lines)
    return "\n".join(lines)


def play_rainbow_intro(duration: float = 2.0) -> None:
    """Show the rainbow-cycling Netron logo for `duration` seconds, then return."""
    sys.stdout.write(HIDE_CURSOR + CLEAR_SCREEN)
    sys.stdout.flush()

    start = time.perf_counter()
    try:
        while True:
            elapsed = time.perf_counter() - start
            if elapsed >= duration:
                break
            # 0.65 turns/s makes the gradient visibly cycle within the intro.
            sys.stdout.write(CURSOR_HOME + render_frame(elapsed * 0.65))
            sys.stdout.flush()
            time.sleep(1 / 30)
    finally:
        sys.stdout.write(Reset + SHOW_CURSOR)
        sys.stdout.flush()


if __name__ == "__main__":
    play_rainbow_intro()
