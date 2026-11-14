---
title: Making sounds
difficulty: 3
language: MicroPython
requires: Laptop with Thonny and a Robot
version: "1.0"
link: https://orionrobots.co.uk/dojo/sounds
pdf_link: https://drive.google.com/file/d/1FrIf357YHjGyzLHJ9PTQjfBKRt-TknCV/view  # the published PDF in the shared drive
hero: [sound-robot.png]
---
Robots can talk in beeps, boops and whoops 🔊. Your robot has a speaker, and we can drive it with code.

You already used **PWM** (pulse width modulation) to control how fast a robot drives. The same trick makes sound! Let’s use it to make some simple sound effects.
<!-- /intro -->

Here’s what we’ll do:

1. **Turn the speaker on**: no switch, no sound!
2. **Make a beep**: one tone, then silence
3. **Make two beeps**: two tones, with a rest between
4. **Loud and soft**: change the volume with PWM
5. **Sweeps and whoops**: slide from one tone to another

## Step 1 - Turn the speaker on 🔈

Find the **beeper** (1) and its **sound switch** (2) on the MakerPi board. If the switch is at **sound off**, **you won’t hear anything**, however good your code is!

Slide it to **sound on**, then move on.

:::: split
::: fig
![The whole board, speaker section highlighted](board-speaker.png){style="width:72mm"}
:::
::: fig
![The beeper and sound switch close up](beeper-switch-closeup.png){style="width:72mm"}
:::
::::

::: tip
💡 No sound later? Check this switch first.
:::

{.nobreak}
## Step 2 - Make a beep

In a **new file**, start with the imports:

```python
from machine import Pin, PWM
import time
```

The speaker is connected to pin 22. We make it a PWM pin:

```python
beeper = PWM(Pin(22))
```

Now the beep itself:

```python {hl="2,3,4" note="3|32768|Half of 65535: a 50% duty cycle"}
try:
    beeper.freq(440)
    beeper.duty_u16(32768)
    time.sleep(0.5)
finally:
    beeper.duty_u16(0)
```

`freq(440)` picks the tone. `duty_u16(32768)` is the **half mark** (half of 65535): the signal is on half the time and off half the time, which makes a steady, even beep. After half a second we set the duty cycle to 0, which is silence.

::: warning
⚠️ Always wrap sound code in `try`/`finally`. The `finally` makes sure the beep ends, even if the program stops part way through. Otherwise the robot could beep forever!
:::

Run it. 🔊

## PWM makes sound too 🎵

That beep was made with **PWM**. When we drove the motors, PWM pulsed the power on and off, and the **duty cycle** said how much of the time it was on.

A speaker pushes air each time it gets a pulse. Pulse it **440 times a second** and you hear a note. The number of pulses a second is the **frequency** (or tone), measured in Hz.

So there are two things to control:

- **Frequency**: how high or low the note is
- **Duty cycle**: how loud it is, and how the beep sounds

:::: split
::: fig
![PWM pulses: the duty cycle drops from 50% to 30%](pwm-sound-wave.png){style="width:80mm"}
:::
::: fig
![PWM pulses: the frequency rises, so the tone gets higher](pwm-sound-freq.png){style="width:80mm"}
:::
::::

{.nobreak}
## Step 3 - Make two beeps

Use the same two imports and `beeper = PWM(Pin(22))` line at the top of your file as in Step 2 (or add to the same file). Let’s play two different tones, with a short rest between them:

```python {hl="2,3,4,5,6,7,8,9,10"}
try:
    beeper.duty_u16(32768)
    beeper.freq(440)
    time.sleep(0.2)
    beeper.duty_u16(0)
    time.sleep(0.1)
    beeper.duty_u16(32768)
    beeper.freq(660)
    time.sleep(0.2)
finally:
    beeper.duty_u16(0)
```

Setting the duty cycle to 0 gives the **rest**: a gap of silence, so the beeps don’t run together.

## Try changing it 🔧

- Change `440` and `660` to other tones. Higher numbers are higher notes.
- Change the `0.1` rest. A short one makes a rapid “bip-bip”, a long one makes “bip … bip”.
- Can you add a third beep?

{.nobreak}
## Step 4 - Loud and soft

A smaller duty cycle makes a quieter beep. Let’s name two volumes:

```python
LOUD = 4096
SOFT = 1024
```

Then use them in a loop to play a loud, soft, loud, soft pattern. A short rest after each beep, with the duty cycle at 0, helps us hear them as separate beeps:

```python
beeper.freq(440)

try:
    for n in range(3):
        beeper.duty_u16(LOUD)
        time.sleep(0.2)
        beeper.duty_u16(0)
        time.sleep(0.1)
        beeper.duty_u16(SOFT)
        time.sleep(0.2)
        beeper.duty_u16(0)
        time.sleep(0.1)
finally:
    beeper.duty_u16(0)
```

Try changing `SOFT` to a smaller number. How quiet can you go before you can’t hear it?

::: tip
💡 This beeper is a **piezo**, so the sound changes in more ways than just volume. Listen for the tone changing a little as you change the numbers!
:::

## Step 5 - Sweeps and whoops

A `for` loop can slide the tone from one value to another. This sweeps up from 300 to 900 in steps of 10:

```python {note="3|range|Start at 300, stop before 900, step 10"}
try:
    beeper.duty_u16(32768)
    for tone in range(300, 900, 10):
        beeper.freq(tone)
        time.sleep(0.01)
finally:
    beeper.duty_u16(0)
```

To go **down**, use a negative step. Put both loops together for a whoop:

```python
for tone in range(300, 900, 10):
    beeper.freq(tone)
    time.sleep(0.01)
for tone in range(900, 300, -10):
    beeper.freq(tone)
    time.sleep(0.01)
```

Try a different step or sleep time for a slow siren or a quick zap.

## What else could you do?

- Can you make a **song** with beeps? Pick notes and rests and chain them together.
- Can you make a robot “laugh”, “cry” or “say yes”?

