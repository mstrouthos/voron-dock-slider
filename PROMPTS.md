# Prompts for Claude or ChatGPT

Copy a prompt, fill in the parts in `[brackets]` and attach the files it names. An assistant that can open links or run in your config folder can read them itself.

Read every answer before you use it. A wrong pin or direction can drive the docks into the head. Remove API keys, passwords and Moonraker secrets from any file you share.

## 1. Fit the config to my board

Attach: your `printer.cfg`, `klipper/dock_slider.cfg` (or `dock_slider_sensorless.cfg` and `dock_slider.py`) and `klipper/README.md`.

```text
I am adding the Voron Dock Slider to my Klipper printer. It uses two stepper motors, one per side, that move one rail together. 0 mm is the swap position on the hard stops and 65 mm is parked.

My printer: [Voron Trident 250 / 300 / other]
My board: [for example BTT Octopus v1.1]
Free stepper slots for left and right: [for example MOTOR_5 and MOTOR_7]
Drivers: [for example TMC2209 with UART]
Homing: [two switches / sensorless]
Motors: [model, rated current, 1.8 or 0.9 degrees per step]

Read the attached files, then:
1. List every pin already used in my printer.cfg, with its section.
2. Give me dock_slider.cfg with the pins for my board and slots. For each pin, name the official pinout or config you took it from. If you are not sure of a pin, say so and leave "CHECK" there. Never guess.
3. Tell me about any pin conflict before you write anything.
4. Keep the macros and their safety checks as they are. Keep variable_safe_y at -1.
5. Tell me which jumpers and wires to fit, with the power off.
6. Do not tell me to run SLIDER_HOME until I have confirmed both motor directions with the belts off.
```

## 2. Take me through the first start

Attach: `klipper/README.md` and your finished config.

```text
Take me through the first start of my Voron Dock Slider, using the attached README. Give me one step at a time and wait for my answer before the next one.
Order: driver check, switches if I have them, motor directions with the belts OFF, belts, trip distances or sensorless tuning, variable_safe_y, first SLIDER_HOME.
For each step give me the exact command, what I should see, and what to do if I see something else. If an answer of mine is unclear or looks unsafe, stop and ask.
```

## 3. Add it to my tool change

Attach: your tool changer config and macros, `klipper/dock_slider.cfg` and `klipper/README.md`.

```text
Add the Voron Dock Slider to my tool change macros. Rules:
- SLIDER_SWAP brings the docks in. It must finish before the head moves toward the docks.
- SLIDER_PARK sends them out. It may only run after the head has moved back.
- Both stop with an error if the nozzle Y is lower than variable_safe_y. Move the head back first; do not remove the check.
- SLIDER_HOME must run once after every restart or motors-off, after X and Y are homed.
- The docks must not be moved while the head is between them.
My tool changer software: [for example klipper-toolchanger]
Show me the change as a before and after for each macro, and explain the order of moves for one full tool change, including the first tool of a print, cancel, pause and an error in the middle of a change. Point out every place where the head and the docks could meet.
```

## 4. Tune sensorless homing

Attach: `klipper/README.md` and `dock_slider_sensorless.cfg`.

```text
Help me tune sensorless homing on my Voron Dock Slider, following "Tuning" in the attached README. Ask me for one test at a time, for the left and the right side separately. Keep a table of the SGTHRS values, and whether each side stopped too early, stopped cleanly or ground against the stop. At the end give me the two driver_SGTHRS values and the range you took them from. If the range is less than about 5, tell me to use switches instead.
```

## 5. Something went wrong

Attach: the part of `klippy.log` around the error, and your slider config.

```text
My Voron Dock Slider gave this error: [paste the message]
Just before it I ran: [command]. The docks were: [in / out / halfway / crooked].
Use the attached log and config. Give me the most likely causes in order, and for each one a check I can do safely, with the power off or by hand first. Do not suggest removing a safety check.
```

## 6. Another printer size or another dock

Attach: the README of your version and, if your assistant can read it, the assembly STEP file.

```text
I want to fit the Voron Dock Slider to [printer and size], with [toolchanger and docks]. It was only tested with A4T-C.
Using the attached README, tell me which parts change and which stay the same. List every measurement I must take on my printer before I cut or print anything: the gap between the front uprights, free space under the top side extrusions, dock height and depth, and how far forward the head must reach. Mark clearly what you calculated and what you assumed.
```
