import math
import os
import shutil
import sys
import time
from Netron import Netron_Handler

# Dense-to-sparse character ramp matching the shader look
ASCII_RAMP = " .:;!1tliCZS08&%BWM#@$"

# ANSI escape helpers
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CURSOR_HOME = "\033[H"
RESET = "\033[0m"


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def enable_windows_ansi() -> None:
    if os.name == "nt":
        os.system("")


def render_eye_frame(
    width: int,
    height: int,
    gaze_x: float,
    gaze_y: float,
    blink: float,
    t: float,
) -> str:
    """
    Procedurally renders one centered frame of the red ASCII eye.
    """
    term_cols, term_rows = shutil.get_terminal_size(fallback=(80, 36))

    # Clamp eye size if the terminal window is smaller than desired
    draw_w = min(width, max(20, term_cols - 2))
    draw_h = min(height, max(10, term_rows - 2))

    pad_left = max(0, (term_cols - draw_w) // 2)
    pad_top = max(0, (term_rows - draw_h) // 2)
    left_margin = " " * pad_left

    lines = [" " * term_cols] * pad_top
    aspect = (draw_w / draw_h) * 0.52

    for row in range(draw_h):
        ny = (row / (draw_h - 1)) * 2.0 - 1.0
        row_chars = [left_margin]

        for col in range(draw_w):
            nx = ((col / (draw_w - 1)) * 2.0 - 1.0) * aspect

            bg_dist = math.hypot(nx * 0.72, ny * 0.95)
            if bg_dist > 1.05:
                row_chars.append(" ")
                continue

            openness = max(0.02, 1.0 - blink)
            lid_span = 0.62 * openness * max(0.0, 1.0 - (nx / 1.28) ** 2)

            if abs(ny) < lid_span:
                ix = nx - gaze_x * 0.34
                iy = ny - gaze_y * 0.18
                iris_r = math.hypot(ix, iy)

                if iris_r < 0.155:
                    noise = math.sin(col * 0.7 + t * 8.0) * math.cos(row * 0.9 - t * 6.0)
                    intensity = 0.08 + 0.05 * max(0.0, noise)
                elif iris_r < 0.38:
                    angle = math.atan2(iy, ix)
                    fibers = 0.5 + 0.5 * math.sin(angle * 26.0 + math.sin(iris_r * 35.0) * 1.6)
                    ring = 1.0 - abs((iris_r - 0.26) / 0.13) * 0.35
                    intensity = 0.30 + 0.42 * fibers * ring
                else:
                    lid_shadow = 1.0 - (abs(ny) / (lid_span + 1e-5)) ** 2.4 * 0.45
                    corner_shadow = max(0.25, 1.0 - (nx / 1.32) ** 2 * 0.65)
                    intensity = 0.92 * lid_shadow * corner_shadow
            else:
                wave = math.sin(nx * 4.5 + t * 2.2) * math.cos(ny * 5.0 - t * 1.7)
                grain = ((col * 17 + row * 31 + int(t * 14)) % 19) / 19.0
                edge_fade = max(0.0, 1.0 - (bg_dist / 1.05) ** 3)
                intensity = (0.12 + 0.14 * max(0.0, wave) + 0.08 * grain) * edge_fade

            intensity = max(0.0, min(1.0, intensity))
            char_idx = int(intensity * (len(ASCII_RAMP) - 1))
            ch = ASCII_RAMP[char_idx]

            r = int(35 + intensity * 220)
            g = int((intensity ** 2.6) * 42)
            b = int((intensity ** 3.0) * 32)

            row_chars.append(f"\033[38;2;{r};{g};{b}m{ch}")

        lines.append("".join(row_chars) + RESET)

    return "\n".join(lines)


def play_eye_intro(duration: float = 3.0) -> None:
    enable_windows_ansi()
    clear_screen()
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()

    waypoints = [
        (0.0, 0.0, 0.0),
        (0.5, -0.65, -0.15),  # dart left
        (1.1, 0.70, 0.10),    # sweep right
        (1.8, 0.25, -0.35),   # glance up-right
        (2.3, 0.0, 0.0),      # lock center
    ]

    start = time.perf_counter()
    try:
        while True:
            elapsed = time.perf_counter() - start
            if elapsed >= duration:
                break

            gx, gy = 0.0, 0.0
            for i in range(len(waypoints) - 1):
                t0, x0, y0 = waypoints[i]
                t1, x1, y1 = waypoints[i + 1]
                if t0 <= elapsed <= t1:
                    u = (elapsed - t0) / (t1 - t0)
                    u = u * u * (3.0 - 2.0 * u)
                    gx = x0 + (x1 - x0) * u
                    gy = y0 + (y1 - y0) * u
                    break

            blink = 0.0
            if 1.38 <= elapsed <= 1.56:
                blink = math.sin(((elapsed - 1.38) / 0.18) * math.pi)

            frame = render_eye_frame(
                width=78,
                height=34,
                gaze_x=gx,
                gaze_y=gy,
                blink=blink,
                t=elapsed,
            )
            sys.stdout.write(CURSOR_HOME + frame)
            sys.stdout.flush()
            time.sleep(1 / 24)
    finally:
        sys.stdout.write(RESET + SHOW_CURSOR)
        sys.stdout.flush()


def multitool_menu() -> None:
    while True:
        clear_screen()
        term_cols, term_rows = shutil.get_terminal_size(fallback=(80, 24))
        menu_lines = [
            "=== MULTITOOL ===",
            "No tools added yet.",
            "",
            "[0] Exit",
            "-" * 24,
        ]

        pad_top = max(0, (term_rows - len(menu_lines) - 2) // 2)
        print("\n" * pad_top, end="")

        for i, line in enumerate(menu_lines):
            pad_left = " " * max(0, (term_cols - len(line)) // 2)
            if i == 0:
                print(f"{pad_left}\033[38;2;220;40;40m{line}\033[0m")
            else:
                print(f"{pad_left}{line}")

        prompt = "Select an option: "
        prompt_pad = " " * max(0, (term_cols - 24) // 2)
        choice = input(f"\n{prompt_pad}{prompt}").strip()

        if choice == "0":
            clear_screen()
            break
        else:
            msg = "No tools configured yet."
            msg_pad = " " * max(0, (term_cols - len(msg)) // 2)
            print(f"{msg_pad}{msg}")
            time.sleep(1.0)


if __name__ == "__main__":
    play_eye_intro(duration=3.0)
    Netron_Handler()
