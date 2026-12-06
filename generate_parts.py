"""
Parametric CAD generator for Wooden Baby Walker Axle Bushings & Adjustable Friction Brake.
Generates STEP and STL files for:
  1. drill_pilot_guide
  2. acetal_tophat_bushing
  3. split_pinch_clamp
"""

import math
from pathlib import Path
import cadquery as cq
import trimesh

# ==============================================================================
# Shared Physical Constraints & Parametric Dimensions (all units in mm)
# ==============================================================================
frame_thickness = 12.0          # Frame side-panel thickness (adjustable)
existing_hole_d = 13.5          # Existing frame hole diameter
target_bore_d = 16.0            # Target enlarged frame bore diameter
axle_nominal_d = 12.0           # Nominal hardwood dowel diameter
axle_skimmed_d = 11.80          # Skimmed dowel journal diameter
axle_top_to_cargo = 21.95       # Measured clearance: cargo bay underside to dowel top
max_radial_clearance = axle_top_to_cargo - (axle_nominal_d / 2.0)  # 15.95 mm

# Part 1: Spade Bit Drill Pilot Plug (simple cylinder, no top-hat flange)
pilot_barrel_od = 13.45
pilot_barrel_h = 11.0
pilot_bore_id = 3.10
pilot_chamfer = 0.5

# Part 2: Slit Top-Hat Bushing (3D-printed PETG)
bushing_bore_id = 12.50         # 0.50 mm running clearance on 12.0 mm dowel (free-spinning when clamp is loose)
bushing_flange_od = 22.0
bushing_flange_h = 1.92         # Matches original laser-cut wood thrust washers
bushing_barrel_od = 16.35       # 0.05 mm press-fit interference for 16.3 mm drilled frame holes
bushing_barrel_h = frame_thickness
bushing_collet_od = 15.50
bushing_collet_h = 10.0
bushing_slit_count = 3
bushing_slit_w = 1.0
bushing_slit_stop_gap = 1.0     # Stops 1.0 mm short of press-fit shoulder
bushing_chamfer = 0.5

# Part 3: Low-Profile Split Pinch-Clamp Collar
clamp_id = 15.55
clamp_od = 23.0
clamp_width_z = 9.0
clamp_slit_w = 1.8
clamp_ear_x_start = 7.0
clamp_ear_x_end = 18.5          # Leaves >= 2.2 mm wall past the M3 hex nut pocket tip (16.26 mm)
clamp_ear_wall_y = 3.6          # Each ear thickness; 3.6 + 1.8 + 3.6 = 9.0 mm total Y
clamp_ear_fillet = 1.5
clamp_screw_x = 13.0
clamp_screw_z = 4.5
clamp_screw_hole_d = 3.3
clamp_nut_af = 5.65             # M3 hex nut across-flats
clamp_nut_depth = 2.6
clamp_head_seat_d = 6.0         # Spotface >= 5.5 mm for M3 SHCS head

OUTPUT_DIR = Path(__file__).parent / "output"


def build_drill_pilot_guide() -> cq.Workplane:
    """Build Part 1: Simple cylindrical Spade Bit Drill Pilot Plug via revolved profile."""
    r_bore = pilot_bore_id / 2.0
    r_barrel = pilot_barrel_od / 2.0
    h_barrel = pilot_barrel_h
    c = pilot_chamfer

    pts = [
        (r_bore, 0.0),
        (r_barrel, 0.0),
        (r_barrel, h_barrel - c),
        (r_barrel - c, h_barrel),
        (r_bore, h_barrel),
    ]
    return (
        cq.Workplane("XZ")
        .polyline(pts)
        .close()
        .revolve(360.0, (0, 0, 0), (0, 1, 0))
    )


def build_acetal_tophat_bushing() -> cq.Workplane:
    """Build Part 2: Slit Top-Hat Acetal Bushing via revolved profile + 3 radial slits."""
    r_bore = bushing_bore_id / 2.0
    r_flange = bushing_flange_od / 2.0
    r_barrel = bushing_barrel_od / 2.0
    r_collet = bushing_collet_od / 2.0

    z_flange_top = bushing_flange_h
    z_barrel_top = z_flange_top + bushing_barrel_h
    z_total = z_barrel_top + bushing_collet_h
    z_slit_bottom = z_barrel_top + bushing_slit_stop_gap
    c = bushing_chamfer

    pts = [
        (r_bore + c, 0.0),
        (r_flange - c, 0.0),
        (r_flange, c),
        (r_flange, z_flange_top),
        (r_barrel, z_flange_top),
        (r_barrel, z_barrel_top),
        (r_collet, z_barrel_top),
        (r_collet, z_total),
        (r_bore + c, z_total),
        (r_bore, z_total - c),
        (r_bore, c),
    ]
    bushing = (
        cq.Workplane("XZ")
        .polyline(pts)
        .close()
        .revolve(360.0, (0, 0, 0), (0, 1, 0))
    )

    # Cut 3 equally spaced radial slits (120 deg apart)
    slit_len_r = r_collet + 2.0
    slit_h_z = (z_total - z_slit_bottom) + 1.0
    for i in range(bushing_slit_count):
        angle_deg = i * (360.0 / bushing_slit_count)
        slit = (
            cq.Workplane("XY")
            .workplane(offset=z_slit_bottom)
            .transformed(rotate=(0, 0, angle_deg))
            .center(slit_len_r / 2.0, 0.0)
            .rect(slit_len_r, bushing_slit_w)
            .extrude(slit_h_z)
        )
        bushing = bushing.cut(slit)

    return bushing


def build_split_pinch_clamp() -> cq.Workplane:
    """Build Part 3: Low-Profile Split Pinch-Clamp Collar."""
    r_in = clamp_id / 2.0
    r_out = clamp_od / 2.0
    total_ear_y = 2.0 * clamp_ear_wall_y + clamp_slit_w  # 9.0 mm
    half_ear_y = total_ear_y / 2.0                       # 4.5 mm
    ear_len_x = clamp_ear_x_end - clamp_ear_x_start
    ear_center_x = (clamp_ear_x_start + clamp_ear_x_end) / 2.0

    # 1. Main collar ring
    ring = (
        cq.Workplane("XY")
        .circle(r_out)
        .extrude(clamp_width_z)
    )

    # 2. Clamping ear block along +X
    ears = (
        cq.Workplane("XY")
        .center(ear_center_x, 0.0)
        .rect(ear_len_x, total_ear_y)
        .extrude(clamp_width_z)
    )
    clamp = ring.union(ears)

    # 3. Fillet the two outer +X corners of the clamping ears (vertical edges at X=16.5, Y=±4.5)
    clamp = clamp.edges(
        cq.selectors.BoxSelector(
            (clamp_ear_x_end - 0.1, -half_ear_y - 0.1, -0.1),
            (clamp_ear_x_end + 0.1, half_ear_y + 0.1, clamp_width_z + 0.1),
        )
    ).fillet(clamp_ear_fillet)

    # 4. Cut central bore (15.55 mm ID)
    bore = (
        cq.Workplane("XY")
        .circle(r_in)
        .extrude(clamp_width_z)
    )
    clamp = clamp.cut(bore)

    # 5. Cut 1.8 mm radial pinch slit along +X
    slit_len_x = clamp_ear_x_end + 2.0
    slit = (
        cq.Workplane("XY")
        .center(slit_len_x / 2.0, 0.0)
        .rect(slit_len_x, clamp_slit_w)
        .extrude(clamp_width_z)
    )
    clamp = clamp.cut(slit)

    # 6. M3 through-hole along Y at (X=13.0, Z=4.5)
    screw_hole = (
        cq.Workplane("XZ")
        .workplane(offset=half_ear_y + 2.0)
        .center(clamp_screw_x, clamp_screw_z)
        .circle(clamp_screw_hole_d / 2.0)
        .extrude(-(total_ear_y + 4.0))
    )
    clamp = clamp.cut(screw_hole)

    # 7. Captured M3 hex nut pocket on -Y exterior face (Y = -4.5 inward by 2.6 mm)
    nut_circum_d = clamp_nut_af / math.cos(math.pi / 6.0)
    nut_pocket = (
        cq.Workplane("XZ")
        .workplane(offset=-half_ear_y - 1.0)
        .center(clamp_screw_x, clamp_screw_z)
        .polygon(6, nut_circum_d)
        .extrude(clamp_nut_depth + 1.0)
    )
    clamp = clamp.cut(nut_pocket)

    # 8. Spotface / flat seat on +Y exterior face (Y = +4.5) for 5.5 mm M3 cap screw head
    spotface = (
        cq.Workplane("XZ")
        .workplane(offset=half_ear_y + 2.0)
        .center(clamp_screw_x, clamp_screw_z)
        .circle(clamp_head_seat_d / 2.0)
        .extrude(-2.0)
    )
    clamp = clamp.cut(spotface)

    return clamp


def export_and_verify(parts: dict[str, cq.Workplane]) -> None:
    """Export STEP and STL files, and run bounding-box, clearance, and manifold checks."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    all_ok = True

    print("=" * 72)
    print("EXPORT & VERIFICATION REPORT")
    print("=" * 72)

    for name, shape in parts.items():
        step_path = OUTPUT_DIR / f"{name}.step"
        stl_path = OUTPUT_DIR / f"{name}.stl"

        cq.exporters.export(shape, str(step_path))
        cq.exporters.export(shape, str(stl_path), tolerance=0.01, angularTolerance=0.1)

        bb = shape.val().BoundingBox()
        mesh = trimesh.load_mesh(str(stl_path))
        is_watertight = bool(mesh.is_watertight)
        is_volume = bool(mesh.is_volume)

        print(f"\n[{name}]")
        print(f"  STEP: {step_path}")
        print(f"  STL:  {stl_path}")
        print(
            f"  BBox: X=[{bb.xmin:.3f}, {bb.xmax:.3f}] ({bb.xlen:.3f} mm), "
            f"Y=[{bb.ymin:.3f}, {bb.ymax:.3f}] ({bb.ylen:.3f} mm), "
            f"Z=[{bb.zmin:.3f}, {bb.zmax:.3f}] ({bb.zlen:.3f} mm)"
        )
        print(f"  STL Watertight: {is_watertight} | Valid Volume: {is_volume}")

        if not is_watertight or not is_volume:
            all_ok = False

        if name == "split_pinch_clamp":
            max_y_radius = max(abs(bb.ymin), abs(bb.ymax))
            ring_radius = clamp_od / 2.0
            clearance_ok = max_y_radius < max_radial_clearance and ring_radius < max_radial_clearance
            print(
                f"  Clearance Check (Y/Z plane max radius): "
                f"{max_y_radius:.3f} mm < {max_radial_clearance:.2f} mm -> "
                f"{'PASS' if clearance_ok else 'FAIL'} "
                f"(air gap = {max_radial_clearance - max_y_radius:.2f} mm)"
            )
            if not clearance_ok:
                all_ok = False

    print("\n" + "=" * 72)
    if not all_ok:
        raise RuntimeError("One or more verification checks failed!")
    print("ALL VERIFICATION CHECKS PASSED.")


def main() -> None:
    parts = {
        "drill_pilot_guide": build_drill_pilot_guide(),
        "acetal_tophat_bushing": build_acetal_tophat_bushing(),
        "split_pinch_clamp": build_split_pinch_clamp(),
    }
    export_and_verify(parts)


if __name__ == "__main__":
    main()
