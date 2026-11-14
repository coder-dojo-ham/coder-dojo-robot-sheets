"""Draw the Making sounds sheet top image: the overhead robot (shared with the robot diagrams) with sound ripples.

Reuses the robot body and wheels from src/worksheets/robot_diagram.py so it matches every other sheet.
Idempotent: re-running rewrites the same file.

usage: uv run python scripts/draw_sound_robot.py <out.svg>
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from worksheets.robot_diagram import BODY, ORANGE, _wheels  # noqa: E402

# Ripples are centred just inside each side wheel and spread outward.
CENTRE_Y = 140
RADII = (38, 62, 86)
HALF_ANGLE = 38  # degrees either side of straight out
SIDES = {"left": (45, -1), "right": (255, 1)}


def ripple(cx, radius, direction, opacity):
    """One arc, bulging away from the robot (direction -1 left, +1 right)."""
    a = math.radians(HALF_ANGLE)
    x, dy = cx + direction * radius * math.cos(a), radius * math.sin(a)
    sweep = 1 if direction == 1 else 0
    return (f'<path d="M{x:.1f},{CENTRE_Y - dy:.1f} A{radius},{radius} 0 0 {sweep} {x:.1f},{CENTRE_Y + dy:.1f}" '
            f'fill="none" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round" opacity="{opacity}"/>')


def ripples():
    opacities = (1.0, 0.7, 0.4)
    return "".join(ripple(cx, r, d, o) for cx, d in SIDES.values() for r, o in zip(RADII, opacities))


def main(out):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-70 30 440 220" width="4.58in" height="2.29in">'
           f'<rect x="-70" y="30" width="440" height="220" fill="#fff"/>{ripples()}{BODY}{_wheels()}</svg>\n')
    Path(out).write_text(svg)


if __name__ == "__main__":
    main(sys.argv[1])
