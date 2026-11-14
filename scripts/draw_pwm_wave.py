"""Draw the two PWM pulse graphs for the Making sounds sheet.

duty:      constant frequency, duty cycle drops from 50% to 30% (volume)
frequency: constant 50% duty, cycles get shorter so the frequency rises (tone)

Idempotent: re-running rewrites the same files.

usage: uv run python scripts/draw_pwm_wave.py <out-dir>   # pwm-sound-wave.svg, pwm-sound-freq.svg
"""
import sys
from pathlib import Path

FONT = "Arimo, Liberation Sans, Arial, sans-serif"
INK, WAVE, NOTE = "#000", "#1a5fb4", "#e4002b"
X0, HIGH_Y, LOW_Y, WIDTH = 20, 90, 170, 400

# (period, duty) for each cycle, in drawing units
DUTY_CYCLES = [(60, d) for d in (0.5, 0.5, 0.43, 0.37, 0.3, 0.3)]
FREQ_CYCLES = [(p, 0.5) for p in (84, 72, 60, 48, 38, 30, 24)]


def wave_path(cycles):
    x, d = X0, [f"M{X0},{LOW_Y}"]
    for period, duty in cycles:
        on = period * duty
        d.append(f"L{x:g},{HIGH_Y} L{x + on:g},{HIGH_Y} L{x + on:g},{LOW_Y} L{x + period:g},{LOW_Y}")
        x += period
    return " ".join(d), x


def label(x, y, text, colour=INK, size=22, anchor="middle"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-weight="bold" '
            f'font-size="{size}" fill="{colour}">{text}</text>')


def cycle_bracket(period):
    y, x1 = LOW_Y + 25, X0 + period
    return (f'<path d="M{X0},{y - 6} V{y + 6} M{X0},{y} H{x1} M{x1},{y - 6} V{y + 6}" stroke="{INK}" stroke-width="2" fill="none"/>'
            + label(X0, y + 28, "one cycle", size=18, anchor="start"))


def graph(title, cycles, left_note, right_note):
    path, end = wave_path(cycles)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} 230" width="4.17in" height="2.4in">'
            f'<rect width="{WIDTH}" height="230" fill="#fff"/>'
            f'<line x1="{X0}" y1="{LOW_Y}" x2="{end + 10:g}" y2="{LOW_Y}" stroke="#999" stroke-width="1.5"/>'
            f'<path d="{path}" fill="none" stroke="{WAVE}" stroke-width="4" stroke-linejoin="round"/>'
            + label(WIDTH / 2, 32, title, size=20)
            + label(X0, HIGH_Y - 14, left_note, NOTE, anchor="start")
            + label(end, HIGH_Y - 14, right_note, NOTE, anchor="end")
            + cycle_bracket(cycles[0][0])
            + "</svg>\n")


def main(out_dir):
    out = Path(out_dir)
    (out / "pwm-sound-wave.svg").write_text(
        graph("Duty cycle: 50% to 30%", DUTY_CYCLES, "50% on", "30% on"))
    (out / "pwm-sound-freq.svg").write_text(
        graph("Frequency (tone): low to high", FREQ_CYCLES, "low tone", "high tone"))


if __name__ == "__main__":
    main(sys.argv[1])
