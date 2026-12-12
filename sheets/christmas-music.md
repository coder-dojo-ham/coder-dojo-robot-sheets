---
title: Christmas music
difficulty: 3
language: MicroPython
requires: Laptop with Thonny and a Robot
version: "1.0"
link: https://orionrobots.co.uk/dojo/christmas
pdf_link: https://drive.google.com/file/d/1WWMCv00XrGVMJ5ayw8fNBW0ioB2DG1Bm/view  # the published PDF in the shared drive
hero: [christmas-robot.png]
---
Your robot can sing 🎄. We start with one beep and finish with a whole Christmas song.

If the **Making sounds** sheet is new to you, it explains how the beeper works.
<!-- /intro -->

Here’s what we’ll do:

1. **Make a beep**
2. **Make two beeps**
3. **A list of beeps**: note beats and rest beats
4. **A scale**: and the first line of *We Wish You a Merry Christmas*
5. **Higher and lower**: notes outside our scale
6. **The whole song**
7. **Your challenge**: more songs to try

## Step 1 - Make a beep 🔈

Find the **beeper** (1) and its **sound switch** (2) on the MakerPi board. Slide the switch to **sound on**, or you won’t hear anything!

:::: split
::: fig
![The whole board, speaker section highlighted](board-speaker.png){style="width:72mm"}
:::
::: fig
![The beeper and sound switch close up](beeper-switch-closeup.png){style="width:72mm"}
:::
::::

In a **new file**, type:

```python
from machine import Pin, PWM
import time

beeper = PWM(Pin(22))
VOLUME = 4096

try:
    beeper.freq(523)
    beeper.duty_u16(VOLUME)
    time.sleep(0.5)
finally:
    beeper.duty_u16(0)
```

Run it. `523` is the tone: a high **C**. A `duty_u16` of 0 is silence, and `finally` makes sure the beep always stops.

{.nobreak}
## Step 2 - Make two beeps

Now two different notes. Change the `try` part to this:

```python {note="5|0|A rest: silence"}
try:
    beeper.freq(523)
    beeper.duty_u16(VOLUME)
    time.sleep(0.4)
    beeper.duty_u16(0)
    time.sleep(0.1)
    beeper.freq(784)
    beeper.duty_u16(VOLUME)
    time.sleep(0.4)
finally:
    beeper.duty_u16(0)
```

## Step 3 - A list of beeps

Typing every beep gets long! Each beep is really just three numbers:

- the **note**: how high it is
- the **note beats**: how long to play it
- the **rest beats**: how long to be quiet afterwards

Music is counted in **beats**. Say how long one beat lasts, under your `VOLUME` line:

```python
BEAT = 0.4  # seconds in one beat
```

Put the beeps in a **list** (some languages call it an **array**), and let a `for` loop play them. Replace the `try` part with:

```python {note="2|0.5|Note beats;3|0.1|Rest beats"}
tune = [
    (523, 0.5, 0.1),
    (523, 1,   0.1),
    (784, 1,   1),
    (659, 0.5, 0.1),
    (523, 2,   0.1),
]

try:
    for note, note_beats, rest_beats in tune:
        beeper.freq(note)
        beeper.duty_u16(VOLUME)
        time.sleep(note_beats * BEAT)
        beeper.duty_u16(0)
        time.sleep(rest_beats * BEAT)
finally:
    beeper.duty_u16(0)
```

Most rests are **very short** (`0.1`): just enough to hear two notes apart. A long rest, like the `1` here, is a pause in the music.

::: tip
💡 Keep this `try` part. It plays every tune on this sheet: from now on you only change the lists above it.
:::

## Step 4 - A scale 🎼

Numbers like 523 are hard to remember. A **scale** is a set of notes going up in order. We can give each note its letter name, using a **dictionary**: you look up a name and get back its number.

```python
scale = {'C': 262, 'D': 294, 'E': 330, 'F': 349,
         'G': 392, 'A': 440, 'B': 494}
```

So `scale['C']` is 262. After B comes a **high C**, one **octave** up: `scale['C'] * 2`.

First, play the scale. Put these lines where your `tune` list was:

```python
tune = []
for name in 'CDEFGAB':
    tune.append((scale[name], 0.5, 0.1))
tune.append((scale['C'] * 2, 0.5, 0.1))
```

Now the first line of the song. Swap those lines for this list:

```python {note="3|* 2|High C: double it"}
tune = [
    (scale['G'],     1,   0.1),  # We
    (scale['C'] * 2, 1,   0.1),  # wish
    (scale['C'] * 2, 0.5, 0.1),  # you
    (scale['D'] * 2, 0.5, 0.1),  # a
    (scale['C'] * 2, 0.5, 0.1),  # mer-
    (scale['B'],     0.5, 0.1),  # -ry
    (scale['A'],     1,   0.1),  # Christ-
    (scale['A'],     1,   0.1),  # -mas
]
```

::: tip
💡 **Double** a note’s number and you get the same note, one octave higher.
:::

## Step 5 - Higher and lower

The song goes above our scale a lot. So let’s move the **whole scale up** an octave. Change your `scale` lines to:

```python
scale = {'C': 523, 'D': 587, 'E': 659, 'F': 698,
         'G': 784, 'A': 880, 'B': 988}
```

Every number is double what it was. These are **octave 5** notes (the old ones were octave 4).

- The high C and D are now just `scale['C']` and `scale['D']`.
- For a note **below** the scale, **halve** it with `// 2`. So `scale['G'] // 2` is the low G.

::: tip
💡 `//` divides and keeps a whole number. The beeper only takes whole numbers.
:::

The first line now looks like this:

```python {note="2|// 2|Low G"}
line_1 = [
    (scale['G'] // 2, 1,   0.1),  # We
    (scale['C'],      1,   0.1),  # wish
    (scale['C'],      0.5, 0.1),  # you
    (scale['D'],      0.5, 0.1),  # a
    (scale['C'],      0.5, 0.1),  # mer-
    (scale['B'] // 2, 0.5, 0.1),  # -ry
    (scale['A'] // 2, 1,   0.1),  # Christ-
    (scale['A'] // 2, 1,   0.1),  # -mas
]

tune = line_1
```

## Step 6 - The whole song 🎅

Add these three lists under `line_1`:

```python {size="10.5"}
line_2 = [
    (scale['A'] // 2, 1,   0.1),  # We
    (scale['D'],      1,   0.1),  # wish
    (scale['D'],      0.5, 0.1),  # you
    (scale['E'],      0.5, 0.1),  # a
    (scale['D'],      0.5, 0.1),  # mer-
    (scale['C'],      0.5, 0.1),  # -ry
    (scale['B'] // 2, 1,   0.1),  # Christ-
    (scale['G'] // 2, 1,   0.1),  # -mas
]
line_3 = [
    (scale['G'] // 2, 1,   0.1),  # We
    (scale['E'],      1,   0.1),  # wish
    (scale['E'],      0.5, 0.1),  # you
    (scale['F'],      0.5, 0.1),  # a
    (scale['E'],      0.5, 0.1),  # mer-
    (scale['D'],      0.5, 0.1),  # -ry
    (scale['C'],      1,   0.1),  # Christ-
    (scale['A'] // 2, 1,   0.1),  # -mas
]
line_4 = [
    (scale['G'] // 2, 0.5, 0.1),  # and
    (scale['G'] // 2, 0.5, 0.1),  # a
    (scale['A'] // 2, 1,   0.1),  # hap-
    (scale['D'],      1,   0.1),  # -py
    (scale['B'] // 2, 1,   0.1),  # new
    (scale['C'],      2,   0.1),  # year
]
```

Then change `tune = line_1` to:

```python
tune = line_1 + line_2 + line_3 + line_4
```

Too slow or too fast? Change `BEAT`.

## Step 7 - Your challenge ⭐

Turn these notes into lists. **C** is `scale['C']`, **D** is `scale['D']`, and so on. A note with **↓** is a low one, so use `// 2`.

The number in brackets is the **note beats**. No number means **1** beat. The **rest beats** are `0.1`, unless it says **rest**.

### Jingle Bells 🔔

| Words | Notes |
| --- | --- |
| Jingle bells, | E E E(2) |
| jingle bells, | E E E(2) |
| jingle all the way, | E G C(1.5) D(0.5) E(4) |
| Oh what fun it is to ride | F F F(1.5) F(0.5) F E E E(0.5) E(0.5) |
| in a one horse open sleigh | E D D E D(2) G(2) |

### O Christmas Tree 🎄

| Words | Notes |
| --- | --- |
| O Christmas tree, O Christmas tree, | G↓ C(0.75) C(0.25) C(1.5) D(0.5) E(0.75) E(0.25) E(1.5) |
| how lovely are your branches! | E(0.5) D(0.75) E(0.25) F B↓ D C rest(1) |

Can you play a song of your own?
