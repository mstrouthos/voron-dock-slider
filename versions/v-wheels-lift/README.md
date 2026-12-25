# V-wheels with lift

The drawer beams are V-slot extrusions that roll between V-wheels. While the row slides out it also rises 60 mm, pulled up by a fixed belt. No extra motor.

3D assembly guide: open `docs/index.html` and choose **V-wheels + lift**.

## Print

ASA or ABS, 0.2 mm layers, 4 walls, 40 % infill, **no supports**. The STL files are already turned the right way. Every part comes as a left (`_l`) and a right (`_r`) file, seen from the front of the printer: print one of each.

| STL (`stl/`) | On the bed | What it does |
|---|---|---|
| `hanger_vwheel_l`, `hanger_vwheel_r` | Front face | Bolts under the top side extrusion. Carries the wheels, motor, idlers, hard stop and switch |
| `lift_mast_l`, `lift_mast_r` | Outer face | Replaces the side arm. The shuttle slides in it; carries the lift idler |
| `lift_shuttle_l`, `lift_shuttle_r` | Top face, upside down | Slides in the mast. Clamps the dock rail and holds the lift belt end |
| `lift_belt_anchor_l`, `lift_belt_anchor_r` | Front face | On top of the side extrusion. Holds the fixed end of the lift belt |
| `belt_end_block_l`, `belt_end_block_r` | Rear face | Rear end of the beam. Holds the tensioner slider |
| `tensioner_slider_l`, `tensioner_slider_r` | Closed side face | Holds the rear belt end. An M3 screw pulls it back |
| `panel_clip_6mm`, 18 pieces | Outer face | Voron panel clip for the front box |

Print one mast and one shuttle first and slide them together. The slot has 0.25 mm of play per side.

STEP files for changes are in `step/`, one per printed part, plus `assembly_v_wheels_lift.step` with the whole mechanism in place, screws included.

## Buy

Totals for both sides.

| Qty | Part | Where |
|---|---|---|
| 2 | 2020 extrusion, **V-slot**, 167.5 mm, both end bores tapped M5 | Drawer beams |
| 8 | Solid V-wheel 23.9 x 10.23 mm with two 625 bearings and 1 mm shim | Four per hanger |
| 4 | Eccentric spacer, 6 mm, M5 (7.12 mm boss) | Inner wheels |
| 4 | M5x30 SHCS + M5 large washer (15 x 1.2 mm) + M5 nyloc nut | Inner wheels |
| 4 | M5x25 SHCS + M5 plain nut, 4 mm thick | Outer wheels. A nyloc nut does not fit the slot |
| 1 | 2020 extrusion, about 316 mm (300 printer: 366 mm) | Dock rail. Measure the gap first, then cut |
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
| 2 | M5x16 BHCS | Masts to beams |
| 2 | M5x16 BHCS + M5 nut + 2 M5 washers + GT2 20T idler as above | Lift idlers |
| 2 | M5x16 SHCS + M5 2020 T-nut | Shuttle to dock rail, top |
| 2 | M5x10 BHCS + M5 2020 T-nut | Shuttle to dock rail, front |
| 4 | M5x12 BHCS + M5 2020 T-nut | Belt anchors |
| 2 | M3x10 SHCS | Belt gate in the anchors |
| 2 | GT2 6 mm open belt, about **200 mm**, trim after fitting (162 mm is used) | Lift belts |

M5 screws into T-nuts end about 1 mm above the slot floor. Do not use longer ones: they bottom out and do not clamp.

## Front box and doors

| Qty | Trident 250 | Trident 300 | Where |
|---|---|---|---|
| 2 | 2020 extrusion 210 mm | same | Uprights |
| 2 | 2020 extrusion 150 mm | same | Upright extensions |
| 2 | 2020 extrusion 370 mm, ends tapped M5 | 420 mm | Front rails, very top and bottom. None at the old frame top: the raised row passes there |
| 6 | 2020 extrusion 61 mm, front end tapped M5 | same | Side rails back to the printer |
| 1 | 2020 extrusion 370 mm | 420 mm | Door header, its top 210 mm below the old frame top |
| 10 | M5x16 BHCS | same | Blind joints |
| 8 | 2020 inside corner bracket + 2 M5x8 BHCS + 2 M5 T-nuts each | same | Side rails and header to the printer |
| 1 | 3 mm panel 383 x 333 | 433 x 333 | Front |
| 2 | 3 mm panel 67 x 183 | same | Sides |
| 2 | 3 mm panel 67 x 143 | same | Sides, upper part |
| 1 | 3 mm panel 383 x 67 | 433 x 67 | Top |
| 1 | 3 mm panel 383 x 67 with an 84 x 11.5 mm notch in the middle of the rear edge | 433 x 67, same notch | Bottom |
| 18 | Printed panel clip + M3x12 SHCS + M3 hammerhead T-nut | same | Panels |
| 4.5 m | Foam tape 3 x 6 mm | a little more | Behind the panels |

Cut both front doors 210 mm shorter at the top. Move the top hinges, the handles and the latch down 210 mm.

## Top hat, 150 mm

The raised docks need more height. The printer’s front top 2020 comes out and becomes one of the four ring pieces.

| Qty | Trident 250 | Trident 300 | Where |
|---|---|---|---|
| 4 | 2020 extrusion 150 mm | same | Uprights on the frame corners |
| 4 | 2020 extrusion 370 mm | 420 mm | New top ring |
| 3 | 3 mm panel 383 x 143 | 433 x 143 | Left, right and rear |
| 1 | The printer’s top panel | same | Moves up |
| 6 | Voron corner panel clip, 6 mm | same | Hat panels |
| 2 | Voron midspan panel clip, 6 mm | same | Hat side panels |
| 14 | M3x12 SHCS + M3 hammerhead T-nut | same | Hat clips |
| 3.1 m | Foam tape 3 x 6 mm | a little more | Behind the hat panels |

How you join the extrusions is up to you. The CAD does not include those screws. The corner clips are in the Voron Trident files.

## Assembly

The 3D guide shows every step.

1. Push an M5 nut up into each of the two pockets under each hanger, flat side up.
2. Push an M5 nut into each side slot of the hanger. Put the two outer wheels in their pockets and fix each with an M5x25 from below, with threadlocker. The wheel must still spin when the screw is tight.
3. Pulley on the motor, hub toward the motor, 2.6 mm from its face. Motor on the hanger with 4 M3x8. It keeps the nuts in place.
4. Idlers: M5x25, washer, idler, washer, nut. No side play, but free to spin. Use threadlocker. Then the switch.
5. Hanger up under the side extrusion with 2 M5x30. Then the two inner wheels on their eccentric spacers, finger tight, turned away from the hanger.
6. Beam in from the front, between the wheels. Turn each eccentric until its wheel just grips, then tighten the nut. Check again after the first hot print.
7. Mast onto the front of the beam with an M5x16 button head. Slide the shuttle in from the top. It must drop by its own weight.
8. Lift idler at the top of the mast.
9. Push the row fully in, set both shuttles down on their seats and clamp the dock rail under them.
10. Belt end block and tensioner slider on the rear of the beam.
11. Drive belt: front end sideways into its toothed slot, along the bottom of the beam with the teeth up, over the front idler, down round the pulley, up over the rear idler, back to the slider. Then tighten the M3x20.
12. Move the row by hand. Both sides must reach their hard stops together. If not, move one belt by a tooth.
13. Lift belt: 10 teeth in the shuttle slot, teeth to the front, over the idler, smooth side down, back to the anchor. Slide the row 5 mm out, pull the belt just tight there and fit the M3x10 gate screw. Both shuttles must leave their seats together. If not, move one anchor.
14. Front box, short doors, docks. Then the Klipper part: [klipper/README.md](../../klipper/README.md).

## Good to know

- The hard stop only takes pulls toward the back. When the head pushes a tool into its dock, only the motors hold the row.
- The V-wheels carry the row sideways, on their flanks. If play appears, set the eccentrics again. Polycarbonate wheels hold their shape better than Delrin when parked hot.
- With the power off, the weight of the row pulls it back in (about 10 N in the model with four tools). Keep the head clear.
- Raising a tool shortens its tube path by up to 60 mm. Leave slack.
- Only its weight holds the row in its seats. If a tool change pushes up, the row can lift.
- The lift adds about 6 to 8 N of pull per motor (estimate).
