# Klipper config for the Voron Dock Slider

Two versions, use only one:

- **With switches:** `dock_slider.cfg` (everything up to "Without switches").
- **Without switches (sensorless):** `dock_slider_sensorless.cfg` + `dock_slider.py`, last section.

`dock_slider.cfg`: two motors, two drivers, two endstops on the BTT Octopus v1.1. Each side stops on its own switch, so homing squares the row.
Needs Klipper from 14 February 2026 or newer. Copy the file next to `printer.cfg` and add `[include dock_slider.cfg]`.

## Wiring (power off)

| | Left (seen from the front) | Right |
|---|---|---|
| Motor and TMC2209 driver (UART jumper as on the other drivers) | MOTOR_5 | MOTOR_7 |
| Switch: COM to GND, NC to the signal pin. Never use the 5 V pin | STOP_5 (PG13) | STOP_7 (PG15) |

These slots are free in Voron's Trident config, so no other motor moves. If your probe is on PG15, give the right switch another free STOP input and change `endstop_pin`.

## Before the first use

1. Set `run_current` for your motors (about 70 % of their rating at most), on both sides.
2. With both belts off the pulleys: `QUERY_ENDSTOPS`. Both switches read `open`; press each by hand and it reads `TRIGGERED`.
3. Still without belts: `MANUAL_STEPPER STEPPER=slider_left SET_POSITION=30 MOVE=35`, then the same with `slider_right`. Each pulley must turn in the direction that pushes its side **out**. If not, add or remove the `!` on that `dir_pin`.
4. Fit the belts. Measure from each switch's click to its hard stop and enter `variable_left_trip` and `variable_right_trip`.
5. Find the lowest nozzle Y where the head clears the docks in the swap position, add a few mm, and enter `variable_safe_y`. The macros refuse to run until it is set.
6. Put the docks about halfway by hand, home X and Y, keep a finger on the power switch and run `SLIDER_HOME`.

## Commands

| Command | What it does |
|---|---|
| `SLIDER_HOME` | Goes in, 1 mm per side in turn, until each switch clicks. Backs off, checks the switches, parks |
| `SLIDER_SWAP` | Docks in, against the stops |
| `SLIDER_PARK` | Docks out, 65 mm |

All three stop with an error if the head is too far forward. After `M84`, an idle timeout or a restart, run `SLIDER_HOME` again: with the motors off, the weight of the row can pull the docks in.
Do not let the idle timeout switch the motors off while the head is over the front.

## Use it in a tool change

The order is always: head back, `SLIDER_SWAP`, change the tool, head back, `SLIDER_PARK`. With [klipper-toolchanger](https://github.com/viesturz/klipper-toolchanger) this can go into its `[toolchanger]` section:

```
before_change_gcode:
    G90
    G0 Y{printer["gcode_macro _SLIDER"].safe_y|float + 5} F12000
    SLIDER_SWAP
after_change_gcode:
    G90
    G0 Y{printer["gcode_macro _SLIDER"].safe_y|float + 5} F12000
    SLIDER_PARK
```

The extra 5 mm covers the Y offsets of the tools; use more if yours are bigger. Add these lines to what you already have there, and lift the nozzle off the print first. This is an example, not tested on a printer: try it slowly, without a print.

At the start of a print, home X and Y first, then run `SLIDER_HOME`. After a restart, check that the head has room to home: the docks may have moved while the motors were off.

## Checked

Run through Klipper's own code (December 2026) with simulated switches, 12 cases: normal, 2 mm crooked at the start, already on the stops, one or both wires broken, a switch that never clicks, not homed, after `M84`, head too far forward. Both sides start and stop together; every fault gives an error.
Not tested on a real board.

# Without switches

`dock_slider_sensorless.cfg`: both sides run in together at 40 mm/s and each motor stops by itself when its TMC2209 feels the hard stop. It then goes out 15 mm and in again: if both sides do not measure 15 mm (within 1 mm), it stops with an error. Then it parks.
Stock Klipper cannot home two motors under one `manual_stepper`, so this needs the small add-on `dock_slider.py`.

## Setup (power off for the jumpers)

1. Drivers in MOTOR_5 (left) and MOTOR_7 (right), with the UART jumper as on the others.
2. Fit the DIAG jumper of driver 5 and driver 7. Plug **nothing** into STOP_5 and STOP_7. If your probe is on STOP_7 (PG15), move the probe to another input first.
3. Copy `dock_slider.py` to `~/klipper/klippy/extras/` and `dock_slider_sensorless.cfg` next to `printer.cfg`, add `[include dock_slider_sensorless.cfg]`, restart the Klipper service. A Klipper reinstall or hard recovery removes the add-on: copy it again.
4. Set `run_current` (both the same) and `variable_safe_y`.
5. Belts off the pulleys: `MANUAL_STEPPER STEPPER=dock SET_POSITION=30 MOVE=35`. Both pulleys must turn in the direction that pushes the docks **out**. If one does not, add or remove the `!` on its `dir_pin`.

## Tuning

Do this with the tools you normally have docked, and again after any change to current, speed, belts or weight. Keep a finger on the power switch: a side that never feels the stop keeps pushing against it.

1. Belts on, head clear, motors off (`M84`), docks about halfway by hand and straight.
2. `SET_TMC_FIELD STEPPER=dock FIELD=SGTHRS VALUE=100` (left), the same with `STEPPER=dock_slider_right`, then `_SLIDER_IN FROM=75`.
3. A side that stops before the end is too sensitive: lower its value. A side that hits the stop hard or grinds: raise it. Move the docks back to halfway by hand (`M84` first) for each try.
4. For each side find the highest and the lowest value that work. Use lowest + one third of the difference, and write it as `driver_SGTHRS`. If they are less than about 5 apart, use the switches instead.
5. Run `SLIDER_HOME` ten times, from different positions. All must pass.

The commands `SLIDER_HOME`, `SLIDER_SWAP` and `SLIDER_PARK` are the same as above. After `M84` or a restart, home again.
If homing stops too early twice in a row close to the parked position, the 15 mm move out can push against the front of the box.
Once homed, a side that loses steps later is not noticed until the next `SLIDER_HOME`. The switch version does not notice it either.

## Checked

In Klipper's own code (December 2026) with scripted stalls: from parked, 2 and 3 mm crooked, already on the stops, stopping too early, one side never stopping, not homed, after `M84`, `safe_y` not set. The sides stop separately and a crooked row comes out straight; faults give an error.
Not tested on a real board. Whether the drivers feel the stop reliably with these motors and this weight can only be found by tuning.

Other boards and tool changers: see [PROMPTS.md](../PROMPTS.md).
