# Klipper config for the Voron Dock Slider

Two versions, use only one:

| | File | Klipper | Tested |
|---|---|---|---|
| [Without switches (sensorless)](#without-switches) | `dock_slider_sensorless.cfg` | Runs on v0.12 and on December 2026 | On a real printer |
| [With switches](#with-switches) | `dock_slider.cfg` | 14 February 2026 or newer | Only in simulation |

Both are plain Klipper macros, no add-on, and give you the same three commands: `SLIDER_HOME`, `SLIDER_SWAP` (docks in) and `SLIDER_PARK` (docks out).

**Back up your config folder before you change anything.** Read [the rules for the head](#use-it-in-a-tool-change) before you add tool changes.

# With switches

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

## Checked: with switches

Run through Klipper's own code (December 2026) with simulated switches, 12 cases: normal, 2 mm crooked at the start, already on the stops, one or both wires broken, a switch that never clicks, not homed, after `M84`, head too far forward. Both sides start and stop together; every fault gives an error.
Not tested on a real board.

# Without switches

`dock_slider_sensorless.cfg`: each TMC2209 feels when its side reaches the hard stop. `SLIDER_HOME` first pushes both sides gently against the stops, then measures each side by itself while the other moves along. That also squares the row. Then it parks.

## Setup

Do the steps in this order. Each one makes the next one safe.

1. **Power off.** Drivers in MOTOR_5 (left) and MOTOR_7 (right), with the UART jumper as on the others. Fit the **DIAG jumper of driver 5 and driver 7**, and on no driver that does not need it. Plug **nothing** into STOP_5 and STOP_7: they share the pins. If your probe is on STOP_7 (PG15), move it to another input.
2. Copy `dock_slider_sensorless.cfg` next to `printer.cfg`, add `[include dock_slider_sensorless.cfg]` and restart. Check that none of its pins is used anywhere else in your config.
3. Set `run_current`, both sides the same: at most about 70 % of the motor's rating. 0.5 A was enough for pancake motors with two A4T-C tools docked.
4. **Directions.** Put the docks about halfway by hand and run `SLIDER_TEST_DIRECTION`. First the left side, then the right, must go **out** 3 mm and back. If one goes in first, add or remove the `!` on its `dir_pin`. Do not go on until both are right.
5. Find the lowest nozzle Y where the head clears the docks in the swap position, add a few mm, and enter `variable_safe_y`. The macros refuse to run until it is set.
6. Home X and Y, move the head back, keep a finger on the power switch and run `SLIDER_TUNE` (below).
7. Enter the two values, restart, home X and Y, and run `SLIDER_HOME` at least five times. All must pass.
8. Run `SLIDER_SWAP` and `SLIDER_PARK`. Look at both sides when parked: nothing may touch. To park further out, raise `variable_park` a few mm at a time and leave at least 1 mm free. In CAD the V-wheel version has about 3 mm; the first printer had more and parks at 78.
9. Optional: `[include g28_with_docks.cfg]`, so that `G28` also homes the docks, after the head.

## Tuning

`SLIDER_TUNE` tries sensitivities from 50 to 130 on each side and prints how far the side moved before its driver stopped it. It takes a few minutes. Do it with the tools you normally have docked, and again after any change to current, speed, belts or weight.

| It prints | Meaning |
|---|---|
| About 8 mm | Right: it felt the stop |
| Clearly less, for example 4 mm | Too sensitive: it stopped before the stop |
| 10 mm | It felt nothing |

Take a value in the middle of the good ones as that side's `driver_SGTHRS`. The two sides are usually different. On the first printer 80 and 90 were right on the left and 70 and 80 on the right, and one step higher stopped too early, so it uses 85 and 75. If only one value works, use switches instead.

## If something is wrong

| What you see | Cause and fix |
|---|---|
| `stopped after 4.0 mm instead of 8` | Too sensitive: lower that side's `driver_SGTHRS`, or run `SLIDER_TUNE` again |
| `No trigger on dock_left after full movement` | The driver never felt the stop: raise the value; check the DIAG jumper and that the STOP plug is empty |
| Loud knocking while homing | The push against the stops is too strong: lower `variable_push_current` (0.3 A). Too low and the docks do not reach the stops |
| `Slider: run SLIDER_HOME first` | Normal after every restart, `M84` or idle timeout: the position is not known any more |
| `head too far forward` | Move the head back to `variable_safe_y` or more. Do not remove the check |
| One side goes the wrong way | `!` on its `dir_pin`, step 4 |
| The bed drops a little at every `G28 X Y` | Not the slider: `z_hop` in `[safe_z_home]` lowers the bed each time while Z is not homed, until it reaches the bottom. Home Z too, or do not repeat it |

Once homed, a side that loses steps later is not noticed until the next `SLIDER_HOME`. The switch version does not notice it either.

## Checked: without switches

- On a Voron 300 with an Octopus v1.1 (MOTOR_6 and MOTOR_7), Klipper v0.12, A4T-C tools, December 2026: homing passed every time after tuning, and 10 tool changes in a row passed without lost steps. Cold and without filament, not yet in a print.
- The file here has other pins (MOTOR_5 instead of MOTOR_6) and default values. That, the current Klipper and `g28_with_docks.cfg` were only run through Klipper's own code (v0.12 and December 2026) with simulated stalls.
- The check for a side that stops too early is also newer than on that printer. There it timed the move, which goes wrong on current Klipper. Here it reads the distance from Klipper. So look closely at the numbers in your first `SLIDER_TUNE`.

# Use it in a tool change

**Rule: while the docks are in, the head only moves straight in and straight out, never sideways.** Otherwise the filament tubes and wires catch on each other. So the docks come in only when the head is already lined up, and go out before it moves to the next dock.

For every dock you visit:

1. Docks out. Move the head to the dock's X, at a Y where it clears the docks (at least `safe_y`).
2. `SLIDER_SWAP`
3. Straight in. Hook or unhook the tool, slowly. Straight back out to the same Y.
4. Check your tool switch. If it is not what you expect, stop there with an error.
5. `SLIDER_PARK`, and only then move sideways.

A change from one tool to another does this twice: once to drop, once to pick up. On the first printer that takes about 20 seconds.

With [klipper-toolchanger](https://github.com/viesturz/klipper-toolchanger) this belongs in the pickup and dropoff moves of each tool. `before_change_gcode` is too early, because the head is not lined up yet. Not tested with it.

## Find a dock's position

The hook decides how a tool sits, so measure with the tool, not from CAD.

1. Home X and Y, line the head up with the dock, then `SLIDER_SWAP`.
2. Switch only the X and Y motors off: `SET_STEPPER_ENABLE STEPPER=stepper_x ENABLE=0`, the same for `stepper_y`. Not `M84`: that also releases the docks.
3. Push the head by hand onto the docked tool until it sits fully and nothing rubs. Let go gently.
4. Run `GET_POSITION` and write down the `mcu:` counts of `stepper_x` and `stepper_y`.
5. `SET_KINEMATIC_POSITION X=150 Y=20`, then `G90` and `G0 Y80 F600`: straight back. `SLIDER_PARK`, `G28 X Y`, and `GET_POSITION` again.
6. For each motor: difference in counts x `rotation_distance` / (`full_steps_per_rotation` x `microsteps`) = A and B in mm. On a CoreXY printer the head moved X = (A + B) / 2 and Y = (A - B) / 2. The dock is at the homed position minus that.

This is good to about 0.4 mm, because the motors snap to a step when they switch on. Finish by eye, 0.5 to 1 mm at a time: watch for rubbing going in, sliding sideways and coming out, and listen. A motor that strains is being pushed against something. Each tool may need its own sideways distance.

Check first that the head can reach the hook of the leftmost dock. On the first printer it touched the slider's left wheel at about X 11.5, and the dock had to move 5 mm to the right.

## Start of a print

Home X and Y first, then run `SLIDER_HOME`. After a restart, check that the head has room to home: the docks may have moved while the motors were off.

Other boards and tool changers: see [PROMPTS.md](../PROMPTS.md). AI agents: read [AGENTS.md](../AGENTS.md).
