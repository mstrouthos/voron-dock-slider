# Voron Dock Slider

A motorised tool dock for Voron toolchangers. The row of docks slides 65 mm out of the printer's front into a box while you print, and comes back in for a tool change. The print area stays free.

**Tested with the [A4T-C](https://github.com/A4T-C/A4T-C) project. Not tested with anything else.** Other tool heads and docks may fit on the 2020 dock rail, but you have to check that yourself.

![Docks in, and docks out in the front box](docs/images/in_out.png)

## Interactive assembly guide

The guide shows the assembly step by step on a Voron Trident 250, for all four versions, with the wiring of the motors and switches to an Octopus v1.1. You can turn the model, move the slider and click any part for its name.

Download the repository and open [`docs/index.html`](docs/index.html) in a browser. It needs an internet connection for the 3D library (three.js) and for the A4T-C docks and tools, which it loads from the A4T-C repository. Without those it shows plain blocks.

## Choose a version

| Version | Slides on | Docks rise 60 mm | Extra work on the printer |
|---|---|---|---|
| [MGN rails](versions/mgn-rails) | 2 MGN9 rails, 160 mm | no | Front box, shorter doors |
| [V-wheels](versions/v-wheels) | 8 V-wheels on V-slot 2020 | no | Front box, shorter doors |
| [MGN rails with lift](versions/mgn-rails-lift) | 2 MGN9 rails, 160 mm, and 2 of 100 mm | yes | Also a 150 mm top hat; the front top 2020 comes out |
| [V-wheels with lift](versions/v-wheels-lift) | 8 V-wheels, and printed slides for the lift | yes | Also a 150 mm top hat; the front top 2020 comes out |

Each version folder has everything for that version: STL files ready to print, STEP files to change, a parts list and the assembly steps.

![The lift version, docks in and docks out](docs/images/lift.png)

## How it works

- Two 2020 beams run front to back under the printer's top side extrusions. The dock rail hangs between them.
- One NEMA17 pancake motor per side pulls its beam with an open GT2 belt.
- In the swap position both sides rest on printed hard stops, so the docks always come back to the same place.
- Each motor has its own driver and homes on its own side, so homing also squares the row.
- Lift versions: a second belt is fixed to the printer. After the first 5 mm of travel it pulls the row up 1 mm for every 1 mm out.

## What you need

- A Voron Trident 250 or 300. The CAD is a Trident 250. The sizes for the 300 are worked out, not modelled.
- Room for 5 docks on a 250 and 6 on a 300, 55 mm apart.
- Two free stepper drivers. The config is written for a BTT Octopus v1.1 with TMC2209 drivers.
- Klipper: any recent version for sensorless homing (tested on v0.12), 14 February 2026 or newer for homing with switches.

## Set it up

1. Choose a version, print its parts and buy the parts in its list.
2. Build it with the 3D guide.
3. Wire the two motors, and two switches if you use them.
4. Follow [klipper/README.md](klipper/README.md): homing with switches or sensorless, then dock positions and tool changes.
5. On another board, or if you want help, paste one of the texts from [PROMPTS.md](PROMPTS.md) into Claude or ChatGPT. An AI agent that works on your printer directly should start with [AGENTS.md](AGENTS.md).

## What has been checked

| What | How |
|---|---|
| Use with A4T-C | Tested |
| Any other toolchanger or printer | Not tested |
| All four versions: clashes over the full travel, screw lengths, printing without supports | Checked in CAD |
| STEP files against the STL files | Compared: same size and volume |
| Sensorless homing and docks in and out | Used on a real Voron 300 with an Octopus v1.1: 10 tool changes in a row, cold, not yet in a print. The self-check in the file was improved since, see [klipper/README.md](klipper/README.md) |
| Homing with switches | Run through Klipper's own code with simulated motors and switches, not on a real board |
| Sizes for the Trident 300 | Calculated only |

Print and test one side first. Make the first moves slowly, with a finger on the power switch.

## A4T-C docks on this rail

Per dock, measured in CAD. These replace the dock screws in the A4T-C parts list.

| Qty | Part | Where |
|---|---|---|
| 5 | M5x12 SHCS | Mount: 1 from behind, 2 from below. Arm: 1 from behind, 1 from above |
| 1 | M5x10 SHCS | Cable arm, from above |
| 6 | M5 2020 drop-in T-nut | One per screw |
| 2 | M5 washer | Under the two heads below the mount |

The dock and tool files are not included here. Get them from [A4T-C](https://github.com/A4T-C/A4T-C).

## Change it

- `versions/*/step/`: every printed part, and each whole assembly with its screws.
- `guide-src/`: the script and geometry behind the 3D guide. Its first lines say how to run it.

## Licence

[GPL-3.0](LICENSE). The panel clip and the printer in the guide come from the [Voron Trident](https://github.com/VoronDesign/Voron-Trident), also GPL-3.0. The docks and tools in the guide are not in this repository: the page loads them from [A4T-C](https://github.com/A4T-C/A4T-C), licensed CC BY-NC-SA 4.0. This is not an official Voron Design or A4T-C project.
