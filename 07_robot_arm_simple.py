#!/usr/bin/env python3
"""
Simplified Robot Arm Design
Working version with essential components
"""

import cadquery as cq

print("Creating Robot Arm Components...")

# 1. Base
print("\n1. Creating base...")
base = (
    cq.Workplane("XY")
    .circle(50)
    .extrude(30)
    .faces(">Z")
    .hole(22)  # Bearing hole
    .faces("<Z")
    .workplane()
    .polarArray(40, 0, 360, 4)
    .hole(4)  # Mounting holes
)
cq.exporters.export(base, "arm_base.step")
print("   ✓ Base created")

# 2. Arm Link
print("2. Creating arm link...")
link = (
    cq.Workplane("XY")
    .rect(150, 40)
    .extrude(20)
)

# Round ends
link = link.edges("|Z").fillet(19)

# Joint holes
link = (
    link.faces(">Z")
    .workplane()
    .pushPoints([(-75 + 20, 0), (75 - 20, 0)])
    .hole(22)
)

# Weight reduction
link = (
    link.faces(">Z")
    .workplane()
    .rarray(40, 1, 2, 1)
    .rect(30, 20)
    .cutThruAll()
)

cq.exporters.export(link, "arm_link.step")
print("   ✓ Arm link created")

# 3. Joint Connector
print("3. Creating joint connector...")
connector = (
    cq.Workplane("XY")
    .circle(25)
    .extrude(25)
    .faces(">Z")
    .hole(8)  # Shaft hole
    .faces(">Z")
    .workplane()
    .polarArray(18, 0, 360, 4)
    .hole(3)  # Set screw holes
)
cq.exporters.export(connector, "arm_connector.step")
print("   ✓ Joint connector created")

# 4. Gripper Base
print("4. Creating gripper base...")
gripper_base = (
    cq.Workplane("XY")
    .rect(50, 50)
    .extrude(10)
    .edges("|Z")
    .fillet(5)
    .faces(">Z")
    .hole(22)  # Bearing hole
    .faces(">Z")
    .workplane()
    .rect(35, 35, forConstruction=True)
    .vertices()
    .hole(3)  # Gripper mounting
)
cq.exporters.export(gripper_base, "arm_gripper_base.step")
print("   ✓ Gripper base created")

# 5. Servo Bracket
print("5. Creating servo bracket...")
bracket = (
    cq.Workplane("XY")
    .rect(50, 45)
    .extrude(5)
)

# Servo mounting holes
bracket = (
    bracket.faces(">Z")
    .workplane()
    .rect(40, 35, forConstruction=True)
    .vertices()
    .hole(2.5)
)

# Center cutout
bracket = (
    bracket.faces(">Z")
    .workplane()
    .rect(25, 20)
    .cutThruAll()
)

cq.exporters.export(bracket, "arm_servo_bracket.step")
print("   ✓ Servo bracket created")

print("\n" + "="*50)
print("✅ Robot Arm Components Complete!")
print("="*50)
print("\nComponents created:")
print("- Base with bearing seat")
print("- Arm link (150mm) with weight reduction")
print("- Joint connector") 
print("- Gripper mounting base")
print("- Servo bracket")
print("\nAll components use 608 bearings (22x8x7mm)")
print("Ready for assembly!")
