# Wooden Baby Walker Adjustable Friction Brake

A 3D-printable, adjustable axle-friction retrofit for wooden baby walkers/trolleys (tested on [this wooden baby walker on Amazon UK](https://www.amazon.co.uk/dp/B0CKTQJLCL)) with `12 mm` dowel axles and `13.5 mm` frame holes (`12 mm` frame thickness). Lets you tune rolling resistance smoothly from **free-running** all the way down to **wheel-traction limit** so new walkers don't outrun the trolley.

## Parts & Bill of Materials

### Printed Parts (in [`output/`](output/))
| Part | Qty | Material | Print Settings | Notes |
| --- | --- | --- | --- | --- |
| `drill_pilot_guide` | 4× | PLA or PETG | 3+ perimeters, 20%+ infill | `13.45 × 11.0 mm` alignment plug (`3.10 mm` center bore) for `16 mm` spade bit (one per hole in case a plug gets chewed on breakthrough) |
| `acetal_tophat_bushing` | 4× | PETG (or ASA) | Flange-down (`Z=0`), 4+ perimeters / 100% infill, no supports | `1.92 mm` thrust flange, `16.35 mm` press-fit barrel, `12.50 mm` running bore, `15.50 mm` slit collet tail |
| `split_pinch_clamp` | 4× | PETG or ASA | Flat on bed, 100% infill, no supports | `15.55 mm` ID low-profile collar (`23 mm` OD) with captured M3 nut pocket |

### Hardware
- **4×** `M3 × 12 mm` (or longer) machine screws — e.g. `M3 × 12 mm` T10 pan head or socket head cap screws (`M3 × 0.5` coarse)
- **4×** `M3` hex nuts

> **Formats included:** `.stl` (3D printing), `.step` (CAD import), and `.sc` (native SolidCraft). Parametric CadQuery source is in [`generate_parts.py`](generate_parts.py).

---

## Installation & Drilling Instructions

### 1. Enlarge the Frame Holes (`13.5 mm` → `16 mm`)
1. Do this **before assembling the trolley** (or remove the axles/wheels if already assembled) so you have clear access to both sides of the wooden side panels.
2. Push one of the printed **`drill_pilot_guide`** (`13.45 mm` OD) plugs into each existing `13.5 mm` frame hole from the **inside** face. They are `11 mm` long (slightly shorter than the `12 mm` wood panel) so the spade bit's outer spurs won't hit the plastic immediately.
3. From the **outside** face, place the center point of a **`16 mm` flat spade bit** into the `3.1 mm` pilot bore of the plug.
4. Drill straight through at moderate speed until the spade bit breaks through the inner face (pushing the pilot plug out—or stop just before breakthrough and finish cleanly from the inside). Repeat for all 4 axle holes.

### 2. Assemble the Bushings & Clamps
1. Press one **top-hat bushing** into each `16 mm` hole from the **outside** (wheel side) so the `1.92 mm` flange sits flush against the outer face of the wood frame and the slotted collet tail protrudes on the inside.
   > **Fit note:** An Irwin `16 mm` flat spade bit cut a `16.3 mm` hole in the wood frame, so the bushing barrel is sized to `16.35 mm` OD (a light, fingers-only press fit). Different spade bits may cut slightly larger or smaller—adjust `bushing_barrel_od` in [`generate_parts.py`](generate_parts.py) to match your measured hole if needed.
2. Press an **M3 hex nut** into the hexagonal pocket of each **split pinch-clamp** and thread in an `M3 × 12 mm` (or longer) screw loosely.
3. Slip a clamp onto each protruding collet tail on the **inside** of the frame (orient the clamping ears away from the cargo bay tray to preserve clearance).
4. Reinstall the `12 mm` dowel axles and wheels.
5. Tighten or loosen each M3 screw to dial in the desired rolling resistance—from completely free-spinning down to the point where wheel traction is the limiting factor.

---

## Photos

### Completed Installation
| Full Underside Assembly | Pinch-Clamp & Collet Close-Up |
| :---: | :---: |
| ![Completed underside installation with all 4 clamps](pics/PXL_20261206_124513402.jpg) | ![Close-up of installed slit bushing and pinch-clamp collar](pics/PXL_20261206_124509105.jpg) |

### Printed Bushings & Stock Measurements
| 3D-Printed PETG Slit Top-Hat Bushings | Measuring Cargo Bay Clearance (`21.95 mm`) |
| :---: | :---: |
| ![3D-printed PETG slit top-hat bushings](pics/PXL_20261206_124530039.jpg) | ![Measuring 21.95 mm clearance under cargo bay](pics/PXL_20261205_152625527.jpg) |

| Stock Axle & Frame Before Mod | `12 mm` Hardwood Dowel Axle |
| :---: | :---: |
| ![Stock axle in 13.5 mm wood frame holes](pics/PXL_20261205_152029359.jpg) | ![12 mm hardwood dowel axle](pics/PXL_20261205_152316774.jpg) |

---

## Regenerating CAD Files
Requires [`uv`](https://docs.astral.sh/uv/) (and optionally `solidcraft-cli` for `.sc` export):
```powershell
uv run --python 3.12 --with cadquery --with trimesh python generate_parts.py
```
