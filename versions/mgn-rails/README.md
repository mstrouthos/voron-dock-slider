# MGN rails

The drawer beams run on MGN9 linear rails.

3D assembly guide: open `docs/index.html` and choose **Rails**.

## Print

ASA or ABS, 0.2 mm layers, 4 walls, 40 % infill, **no supports**. The STL files are already turned the right way. Every part comes as a left (`_l`) and a right (`_r`) file, seen from the front of the printer: print one of each.

| STL (`stl/`) | On the bed | What it does |
|---|---|---|
| `hanger_l`, `hanger_r` | Front face | Bolts under the top side extrusion. Carries the carriages, motor, idlers, hard stop and switch |
| `side_arm_l`, `side_arm_r` | Inner face | Joins beam and dock rail. Holds the front belt end and touches the hard stop |
| `belt_end_block_l`, `belt_end_block_r` | Rear face | Rear end of the beam. Holds the tensioner slider |
| `tensioner_slider_l`, `tensioner_slider_r` | Closed side face | Holds the rear belt end. An M3 screw pulls it back |
| `panel_clip_6mm`, 16 pieces | Outer face | Voron panel clip for the front box |

STEP files for changes are in `step/`, one per printed part, plus `assembly_mgn_rails.step` with the whole mechanism in place, screws included.

## Buy

Totals for both sides.

| Qty | Part | Where |
|---|---|---|
| 2 | 2020 extrusion, T-slot, 167.5 mm, both end bores tapped M5 | Drawer beams |
| 2 | MGN9 rail, 160 mm | Outer face of the beams, 6 mm behind the front end |
| 4 | MGN9H carriage | Two per hanger |
| 16 | M3x10 SHCS | Carriages to hangers |
| 8 | M3x8 SHCS + M3 2020 T-nut | Rails to beams, holes 1, 3, 6 and 8 |
| 1 | 2020 extrusion, about 316 mm (300 printer: 366 mm), both end bores tapped M5 | Dock rail. Measure the gap first, then cut |
| 4 | M5x30 SHCS + M5 2020 T-nut | Hangers to the top side extrusions |
| 2 | NEMA17 pancake motor, body 25 mm or shorter, 5 mm shaft, cable out of the side | One per hanger |
| 8 | M3x8 SHCS | Motors |
| 2 | GT2 20T pulley, 5 mm bore, 6 mm belt | Motors |
| 4 | GT2 20T toothed idler, 6 mm belt, 5 mm bore, up to 9 mm wide | Two per hanger |
| 4 | M5x25 BHCS + M5 nut + 2 M5 washers | Idler axles |
| 2 | GT2 6 mm open belt, **266 mm** | Drive belts |
| 2 | M5x16 SHCS | Belt end blocks |
| 2 | M3x20 SHCS + M3 nut | Belt tensioners |
| 2 | Micro switch with lever, D2F-L size + 2 M2x12 screws each | Homing. Not needed for sensorless homing |
| 2 | M5x25 SHCS | Side arms to beams |
| 2 | M5x30 SHCS | Side arms to dock rail |

M5 screws into T-nuts end about 1 mm above the slot floor. Do not use longer ones: they bottom out and do not clamp.

Use T-slot 2020 for the beams. In a V-slot beam the 9 mm rail drops into the groove.

## Front box and doors

| Qty | Trident 250 | Trident 300 | Where |
|---|---|---|---|
| 2 | 2020 extrusion 210 mm | same | Uprights |
| 2 | 2020 extrusion 370 mm, ends tapped M5 | 420 mm | Front rails, top and bottom |
| 4 | 2020 extrusion 61 mm, front end tapped M5 | same | Side rails back to the printer |
| 1 | 2020 extrusion 370 mm | 420 mm | Door header, its top 210 mm below the old frame top |
| 8 | M5x16 BHCS | same | Blind joints |
| 6 | 2020 inside corner bracket + 2 M5x8 BHCS + 2 M5 T-nuts each | same | Side rails and header to the printer |
| 1 | 3 mm panel 383 x 183 | 433 x 183 | Front |
| 2 | 3 mm panel 67 x 183 | same | Sides |
| 1 | 3 mm panel 383 x 67 | 433 x 67 | Top |
| 1 | 3 mm panel 383 x 67 with an 84 x 11.5 mm notch in the middle of the rear edge | 433 x 67, same notch | Bottom |
| 16 | Printed panel clip + M3x12 SHCS + M3 hammerhead T-nut | same | Panels |
| 3 m | Foam tape 3 x 6 mm | a little more | Behind the panels |

Cut both front doors 210 mm shorter at the top. Move the top hinges, the handles and the latch down 210 mm.

## Assembly

The 3D guide shows every step.

1. Push an M5 nut up into each of the two pockets under each hanger, flat side up.
2. Pulley on the motor, hub toward the motor, 2.6 mm from its face. Motor on the hanger with 4 M3x8. It keeps the nuts in place.
3. Idlers: M5x25, washer, idler, washer, nut. No side play, but free to spin. Use threadlocker. Then the switch.
4. Hanger up under the side extrusion with 2 M5x30. Then both carriages, with M3x10 from the outer side, before the side panel goes on.
5. Rail onto the beam, then beam into the carriages from the front.
6. Side arm onto the front of the beam: the beam goes 3 mm in. Dock rail between the two side arms: its ends go 6 mm in.
7. Belt end block and tensioner slider on the rear of the beam.
8. Drive belt: front end sideways into its toothed slot, along the bottom of the beam with the teeth up, over the front idler, down round the pulley, up over the rear idler, back to the slider. Then tighten the M3x20.
9. Move the row by hand. Both sides must reach their hard stops together. If not, move one belt by a tooth.
10. Front box, short doors, docks. Then the Klipper part: [klipper/README.md](../../klipper/README.md).

## Good to know

- The hard stop only takes pulls toward the back. When the head pushes a tool into its dock, only the motors hold the row.
