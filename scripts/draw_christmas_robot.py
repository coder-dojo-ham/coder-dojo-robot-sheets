"""Draw the Christmas music sheet top image: the beeping robot with a sprig of holly either side.

Reuses the robot and sound ripples from draw_sound_robot.py. Idempotent: re-running rewrites the same file.

usage: uv run python scripts/draw_christmas_robot.py assets/christmas-music/src/christmas-robot.svg
then:  uv run --with playwright python scripts/gdocs/render_svg.py assets/christmas-music/src/christmas-robot.svg \
           assets/christmas-music/christmas-robot.png
"""
import sys
from pathlib import Path

from draw_sound_robot import BODY, _wheels, ripples

LEAF_GREEN = "#1e7a3c"
VEIN_GREEN = "#8fd19e"
BERRY_RED = "#d7152e"

# One holly leaf pointing right from (0, 0): each curve bows inwards so the tips stay spiky.
LEAF = ("M0,0 Q14,-8 16,-23 Q26,-12 36,-25 Q44,-12 57,-19 Q59,-7 76,0 "
        "Q59,7 57,19 Q44,12 36,25 Q26,12 16,23 Q14,8 0,0 Z")
LEAF_ANGLES = (-100, 180, 100)  # degrees; the sprig opens away from the robot (left-hand side)
BERRIES = ((-8, -8), (8, -5), (-1, 9))
SPRIG_Y = 140
LEFT_X, RIGHT_X = -95, 395


def leaf(angle):
    return (f'<g transform="rotate({angle})">'
            f'<path d="{LEAF}" fill="{LEAF_GREEN}"/>'
            f'<path d="M6,0 L62,0" stroke="{VEIN_GREEN}" stroke-width="2.5" stroke-linecap="round"/>'
            f'</g>')


def berry(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="11" fill="{BERRY_RED}"/>'
            f'<circle cx="{x - 3}" cy="{y - 4}" r="3" fill="#fff" opacity="0.7"/>')


def sprig(x, mirrored=False):
    flip = " scale(-1,1)" if mirrored else ""
    parts = "".join(leaf(angle) for angle in LEAF_ANGLES) + "".join(berry(*spot) for spot in BERRIES)
    return f'<g transform="translate({x},{SPRIG_Y}){flip}">{parts}</g>'


def main(out):
    holly = sprig(LEFT_X) + sprig(RIGHT_X, mirrored=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-180 30 660 220" width="6.87in" height="2.29in">'
           f'<rect x="-180" y="30" width="660" height="220" fill="#fff"/>'
           f'{holly}{ripples()}{BODY}{_wheels()}</svg>\n')
    Path(out).write_text(svg)


if __name__ == "__main__":
    main(sys.argv[1])
