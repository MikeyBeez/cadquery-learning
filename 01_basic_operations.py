#!/usr/bin/env python3
"""
CadQuery Learning Examples - Basic Operations
Learning the fundamental concepts of CadQuery
"""

import cadquery as cq

# Example 1: Simple Box
print("Example 1: Creating a simple box")
box = cq.Workplane("XY").box(20, 20, 10)
cq.exporters.export(box, "01_simple_box.step")

# Example 2: Box with a hole
print("Example 2: Box with a centered hole")
box_with_hole = (
    cq.Workplane("XY")
    .box(30, 30, 10)
    .faces(">Z")  # Select top face
    .hole(10)     # Add 10mm diameter hole
)
cq.exporters.export(box_with_hole, "02_box_with_hole.step")

# Example 3: Multiple holes in corners
print("Example 3: Box with corner holes")
box_corner_holes = (
    cq.Workplane("XY")
    .box(40, 40, 10)
    .faces(">Z")
    .workplane()
    .rect(30, 30, forConstruction=True)  # Construction rectangle
    .vertices()  # Select all 4 vertices
    .hole(5)     # Add 5mm holes at each vertex
)
cq.exporters.export(box_corner_holes, "03_box_corner_holes.step")

# Example 4: Cylinder
print("Example 4: Simple cylinder")
cylinder = (
    cq.Workplane("XY")
    .circle(15)  # 15mm radius circle
    .extrude(25) # Extrude 25mm high
)
cq.exporters.export(cylinder, "04_cylinder.step")

# Example 5: Cylinder with concentric hole (tube)
print("Example 5: Tube (cylinder with hole)")
tube = (
    cq.Workplane("XY")
    .circle(20)    # Outer radius
    .circle(15)    # Inner radius
    .extrude(30)   # Extrude to create tube
)
cq.exporters.export(tube, "05_tube.step")

# Example 6: Filleted edges
print("Example 6: Box with rounded edges")
filleted_box = (
    cq.Workplane("XY")
    .box(30, 30, 15)
    .edges("|Z")  # Select vertical edges
    .fillet(3)    # 3mm radius fillet
)
cq.exporters.export(filleted_box, "06_filleted_box.step")

# Example 7: Chamfered edges
print("Example 7: Box with chamfered edges")
chamfered_box = (
    cq.Workplane("XY")
    .box(30, 30, 15)
    .edges(">Z")  # Select top edges
    .chamfer(2)   # 2mm chamfer
)
cq.exporters.export(chamfered_box, "07_chamfered_box.step")

print("\nAll examples created successfully!")
print("Files created: 01_simple_box.step through 07_chamfered_box.step")
