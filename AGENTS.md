# For AI agents setting up the Voron Dock Slider

You are helping someone put this slider on their own Klipper printer. It moves real hardware: a wrong pin, direction or order can drive the docks into the head. `klipper/README.md` has the full steps and the reasons. This page is what an agent needs on top of that.

## Ground rules

- Back up the whole config folder before the first change. Never go back to an old config without checking what is wired to each pin now.
- Read the user's complete config, includes too. List every used pin before you choose any. Take pins from the board maker's pinout. If you are not sure, ask; never guess.
- Do not move or heat anything until the user says they are at the printer and it is clear. Say what will move before it moves.
- Do not remove or weaken a check (`safe_y`, `_SLIDER_READY`, the tool switch) to get past an error.
- Restart Klipper only when it is idle. Every restart forgets the slider's position: `SLIDER_HOME` again.
- Jumpers and plugs: only with the power off, done by the user.

## Find out first

Board and Klipper version. Free stepper slots. Which side is which motor, seen from the front. Drivers (sensorless needs TMC2209 with UART and DIAG). Motor rating. Switches or sensorless. Tool changer software, and whether a switch detects a tool on the head. What else uses the STOP pins of those slots.

## Order

1. Config with the user's pins, `variable_safe_y` left at -1. Restart, no errors.
2. `SLIDER_TEST_DIRECTION` (sensorless) with the docks halfway. **The user** confirms that each side goes out first.
3. The user finds `variable_safe_y`.
4. `SLIDER_TUNE`. Read the distances from the console, take the middle of the good range for each side.
5. `SLIDER_HOME` five times or more, then `SLIDER_SWAP` and `SLIDER_PARK`. The user looks at the clearance when parked.
6. `g28_with_docks.cfg`, if wanted.
7. Dock positions, one tool at a time. Then slow tool changes, then 10 in a row. Home before and after and compare the motor counts from `GET_POSITION`: up to about 0.15 mm difference is only the endstop.

Do not skip ahead because an earlier step "should work".

## Rule for every tool change

While the docks are in, the head only moves straight in and out. Never sideways: the filament tubes catch. `_SLIDER.docks_in` tells you. After an error, back the head straight out, then `SLIDER_PARK`, then anything else.

## Working through Moonraker

- State: `GET /printer/objects/query?gcode_macro%20_SLIDER&stepper_enable&toolhead`. Console: `GET /server/gcode_store?count=50`.
- Commands: `POST /printer/gcode/script?script=...` answers only when the command has finished. `SLIDER_HOME` takes about 15 seconds and `SLIDER_TUNE` some minutes, so the web server in front may answer 504 while the printer carries on. Do not send it again: watch the console and the state.
- Add `M400` when you need to know that a move has ended.
- After uploading a file, read it back and compare it before you restart.
- Send one command, check the result, then send the next. Stop at the first error.

## Klipper traps found on the way

- A macro is worked out completely before its first line runs. A value that changes during the macro (a switch, a position) must be read in a second macro, called after `M400`.
- Two `MANUAL_STEPPER` moves start together only with `SYNC=0` on the first one, after `M400` and a short `G4`. `_SLIDER_MOVE` does this; use it.
- `phase_offset_position` of a TMC driver is empty after a restart until a homing move or the end of the running macro. `_SLIDER_SENSE` makes a 0.1 mm homing move for that. Do not "clean it up".
- Too slow a homing speed gives the driver nothing to feel. Change speed or current and you must tune again.
- `M84` and the idle timeout release the docks too. To free only the head, use `SET_STEPPER_ENABLE` for `stepper_x` and `stepper_y`.
- `z_hop` in `[safe_z_home]` lowers the bed at every `G28 X Y` while Z is not homed. Many homings in a row drive the bed to the bottom.
- The user sees and hears what you cannot: rubbing, a straining motor, a tool that is not fully in its dock. The tool switch does not show those. Ask after each change.
