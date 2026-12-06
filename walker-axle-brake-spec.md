# Project Brief: Wooden Baby Walker Axle Bushings & Adjustable Friction Brake

## 1. Objective & Context
Generate manufacturing-ready 3D CAD files (`.step` for CAD import into SolidCraft/Onshape and `.stl` for 3D printing) for an adjustable axle-friction retrofit on a wooden baby walker:
1. **Drill Pilot Plug (`drill_pilot_guide.step` / `.stl`)** — 3D-printed alignment jig to enlarge existing `13.5 mm` frame holes to `16.0 mm` using a flat spade bit.
2. **Slit Top-Hat Bushing (`acetal_tophat_bushing.step` / `.stl`)** — Lathe-turned acetal (POM) plain bearing with an integrated slotted collet tail (CAD model needed for assembly verification and slit layout).
3. **Split Pinch-Clamp Collar (`split_pinch_clamp.step` / `.stl`)** — 3D-printed PETG/ASA clamping collar that squeezes the slotted acetal collet tail around the `12 mm` wooden dowel axle to provide tunable rotational drag.

---

## 2. Physical Constraints & Measured Geometry
- **Existing Frame Hole Diameter:** `13.5 mm`
- **Target Enlarged Frame Bore:** `16.0 mm` (`8.0 mm` radius)
- **Axle Diameter:** Nominal `12.0 mm` hardwood dowel (journals will be skimmed on the lathe to a uniform `11.80 mm`).
- **Frame Side-Panel Thickness:** `12.0 mm` (parameterise `frame_thickness` clearly at the top of the script so it can be adjusted if needed).
- **Radial Clearance Constraint (CRITICAL):** Measured clearance from the underside of the wooden cargo bay tray to the top surface of the `12 mm` dowel is `21.95 mm`.
  - Distance from axle centreline to cargo bay underside = `21.95 mm - (12.0 mm / 2) = 15.95 mm`.
  - **Hard Limit:** Any part mounted on the inner side of the frame (specifically the split pinch-clamp collar) MUST have an outer radius strictly less than `14.0 mm` (`OD <= 24.0 mm`) to preserve a safe air gap under the cargo bay.

---

## 3. Part Specifications (All Units in Millimetres)

### Part 1: Spade Bit Drill Pilot Plug (`drill_pilot_guide`)
- **Quantity:** 1× (3D printed, PLA/PETG)
- **Purpose:** Inserts from the inside of the wooden side panel into the existing `13.5 mm` bore to centre the `3.0 mm` point of a `16 mm` spade bit drilling from the outside.
- **Dimensions:**
  - **Stop Flange:** `20.0 mm` OD × `2.5 mm` height.
  - **Pilot Barrel:** `13.45 mm` OD × `11.0 mm` height (concentric on top of the stop flange; slightly shorter than the `12 mm` panel thickness so the spade bit spurs do not strike the plastic immediately).
  - **Central Through-Bore:** `3.10 mm` ID through the entire part (`13.5 mm` total Z-height).
  - **Edge Finishing:** `0.5 mm × 45°` chamfer on the leading edge of the `13.45 mm` barrel for easy insertion.

### Part 2: Slit Top-Hat Acetal Bushing (`acetal_tophat_bushing`)
- **Quantity:** 4× (Lathe-turned from Acetal/POM bar stock; CAD output used for fit check)
- **Axis Alignment:** Revolve/extrude along the Z-axis starting at `Z = 0` (outer wheel-side thrust face).
- **Dimensions:**
  - **Through-Bore (ID):** `11.85 mm` (running clearance for `11.80 mm` skimmed dowel).
  - **Outer Thrust Flange:** `22.0 mm` OD × `2.5 mm` thick (`Z = 0` to `Z = 2.5 mm`).
  - **Press-Fit Barrel:** `16.05 mm` OD × `12.0 mm` long (`Z = 2.5 mm` to `Z = 14.5 mm`; slight interference fit for the `16.0 mm` wood bore).
  - **Inner Collet Tail:** `15.50 mm` OD × `10.0 mm` long (`Z = 14.5 mm` to `Z = 24.5 mm`).
  - **Collet Slits:** `3` equally spaced radial slits (`120°` apart), each `1.0 mm` wide, cut axially from the tail tip (`Z = 24.5 mm`) down to `Z = 15.5 mm` (stopping `1.0 mm` short of the `16.05 mm` press-fit shoulder).
  - **Chamfers:** `0.5 mm × 45°` chamfer on outer flange perimeter and inner bore entry edges.

### Part 3: Low-Profile Split Pinch-Clamp Collar (`split_pinch_clamp`)
- **Quantity:** 4× (3D printed in PETG or ASA, 100% infill)
- **Purpose:** Slips over the `15.50 mm` OD acetal collet tail on the inside of the frame and compresses it radially via a single tangential M3 screw.
- **Dimensions:**
  - **Main Collar Ring:**
    - `15.55 mm` ID
    - `23.0 mm` OD (`11.5 mm` radius — leaves `~4.45 mm` clearance below the cargo bay tray)
    - `9.0 mm` axial width (`Z = 0` to `Z = 9.0 mm`)
  - **Clamping Split & Ears:**
    - Radial pinch slit: `1.8 mm` wide cutting completely through one wall of the ring (`+X` direction) from the bore out through the clamping ears.
    - Tangential clamping ears extending along `+X` from `X = 7.0 mm` to `X = 16.5 mm` (total ear projection `~5.0 mm` beyond the `11.5 mm` ring radius).
    - Ear thickness: `3.6 mm` on each side of the `1.8 mm` slit (`9.0 mm` total Y-span across both ears + gap), matching the `9.0 mm` Z-width.
    - Round the outer `+X` corners of the clamping ears with a `1.5 mm` fillet.
  - **Fastener Hardware Cutouts (centred at `X = 13.0 mm`, `Z = 4.5 mm`, axis along `Y`):**
    - **Through-Hole:** `3.3 mm` diameter clearance hole through both ears for an `M3 × 16 mm` socket head cap screw.
    - **Captured Hex Nut Pocket (on the `-Y` lower ear exterior face):** Hexagonal recess `5.65 mm` across-flats (`6.52 mm` circumscribed circle diameter), `2.6 mm` deep, sized for a snug press-fit standard `M3` hex nut.
    - **Counterbore / Flat Seat (on the `+Y` upper ear exterior face):** Ensure a clean flat bearing face perpendicular to the `Y`-axis for the M3 cap screw head (`5.5 mm` diameter).

---

## 4. Implementation & Output Requirements for Coding Agent
1. **Tooling:** Write a clean, parametric Python script using **`cadquery`** (preferred, as it natively exports clean B-Rep `.step` solids alongside `.stl` meshes). If `cadquery` is unavailable in the environment, fall back to `build123d` or `openscad` (`.stl` only).
2. **Directory Structure:** Output all files into `./output/`:
   - `./output/drill_pilot_guide.step` & `./output/drill_pilot_guide.stl`
   - `./output/acetal_tophat_bushing.step` & `./output/acetal_tophat_bushing.stl`
   - `./output/split_pinch_clamp.step` & `./output/split_pinch_clamp.stl`
3. **Verification Checks:** Before finishing, have the script programmatically verify and print:
   - Bounding box dimensions of each part.
   - Confirmation that `split_pinch_clamp` maximum radius in the `Y`/`Z` clearance plane (`11.5 mm`) is strictly `< 15.95 mm`.
   - Watertight manifold check on all exported `.stl` meshes.