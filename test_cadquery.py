#!/usr/bin/env python3
"""Test CadQuery installation and create a simple part."""

import cadquery as cq

# Create a simple box with a hole
result = cq.Workplane("XY").box(30, 30, 10).faces(">Z").hole(10)

# Export as STEP file
cq.exporters.export(result, "test_box.step")

# Export as STL file for 3D printing
cq.exporters.export(result, "test_box.stl")

print("Successfully created test_box.step and test_box.stl")
print(f"Box dimensions: 30x30x10mm with a 10mm hole")
