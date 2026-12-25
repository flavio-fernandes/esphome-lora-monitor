# Enclosures

[Back to the README](../README.md)

Both cases print without supports. The files are in [`enclosures/stl/`](../enclosures/stl/), already lying the right way up.

| File | Size on the bed | Status |
|---|---|---|
| `fit_test.stl` | 35 x 30 mm | Print this first |
| `house_base.stl`, `house_lid.stl` | 72 x 70 mm each | Printed, and the board fits |
| `shed_base.stl`, `shed_lid.stl` | 156 x 78 mm and 122 x 78 mm | Printed, and both boards fit |

**They are made for boards with header pins pointing down.** The board stands on a post that fits between the two rows of pins.

## Print

| Setting | Value |
|---|---|
| Layers | 0.2 mm |
| Walls | 4 |
| Infill | 25% |
| Supports | Off |
| Material | PLA is fine indoors. For a shed, use PETG or ASA: PLA can soften in summer heat |

Start with `fit_test.stl`. It uses about 6 g and tells you whether your board fits. If the post is too tight or too loose, measure the gap between the two black plastic strips under your board, change `pin_strip_gap` in the script, and [make the parts again](#change-the-design).

## House case

![Inside the house case](../images/house-open.jpg)

1. Put a strip of foam tape on the post and press the board onto it, USB towards the opening, the other end against the small tab.
2. Stick the antennas down flat, side by side. Don't overlap them.
3. Close the lid with four M3 x 35 mm screws and nuts, or short #8 wood screws straight into the plastic.

![The USB end](../images/house-closed.jpg)

## Shed case

![The shed case](../images/shed-case.png)

![Circuit board in, SHED still out](../images/shed-parts.jpg)

It holds SHED and an [Adafruit half-size Perma-Proto](https://www.adafruit.com/product/1609).

1. Fix SHED on its post, as above.
2. Lay the circuit board on its two posts, with the battery wire towards the openings. Hold it with two M3 x 6 mm screws, straight into the plastic.
3. Lead the battery wire out through the narrow slot beside the USB opening.
4. Stick the LoRa antenna flat against the wall on the far side from the battery wire, or inside the lid.

   ![Both boards in place](../images/shed-open.jpg)

5. Close the lid with four M3 x 12 mm screws. They cut their own thread, so stop when they are snug.
6. Screw it to a wall stud through the two tabs, **with the openings facing down**, so that water runs off the cables instead of into the case.

It is not waterproof. Keep it indoors, out of the rain, and away from the battery's vents.

## Change the design

Every size is a number at the top of [`make_enclosures.py`](../enclosures/make_enclosures.py). With Docker, from the main folder:

```bash
docker build -t enclosures enclosures
```

```bash
docker run --rm -v "$PWD/enclosures:/work" enclosures
```

That rewrites all the STL and STEP files. Prefer CAD? The files in [`enclosures/step/`](../enclosures/step/) open in Fusion 360, FreeCAD and others.
