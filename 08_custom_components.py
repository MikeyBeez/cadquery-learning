#!/usr/bin/env python3
"""
Robot Design from Specifications - Working Version
Creating custom components based on requirements
"""

import cadquery as cq

print("Designing Custom Robot Components from Specifications...\n")

# 1. NEMA 17 Stepper Motor Mount
print("1. Creating NEMA 17 stepper motor mount...")
# NEMA 17 specifications: 42.3mm square, 31mm mounting holes
nema17_mount = (
    cq.Workplane("XY")
    .rect(60, 60)
    .extrude(5)
    .edges("|Z")
    .fillet(3)
)

# Motor body cutout
nema17_mount = (
    nema17_mount.faces(">Z")
    .workplane()
    .rect(42.3, 42.3)
    .cutBlind(-3)
)

# Mounting holes for NEMA 17 (31mm square pattern)
nema17_mount = (
    nema17_mount.faces(">Z")
    .workplane()
    .rect(31, 31, forConstruction=True)
    .vertices()
    .hole(3)
)

# Shaft clearance hole
nema17_mount = nema17_mount.faces(">Z").hole(22)

cq.exporters.export(nema17_mount, "custom_01_nema17_mount.step")
print("   ✓ NEMA 17 mount complete")

# 2. Variable Wheel Design
print("2. Creating 80mm robot wheel...")
wheel_diameter = 80
wheel_width = 30
hub_diameter = 12

wheel = (
    cq.Workplane("XY")
    .circle(wheel_diameter/2)
    .circle(wheel_diameter/2 - 5)
    .extrude(wheel_width)
)

# Hub
wheel = wheel.union(
    cq.Workplane("XY")
    .circle(hub_diameter)
    .extrude(wheel_width)
)

# Hub hole (6mm hex)
wheel = wheel.faces(">Z").polygon(6, 12).cutThruAll()

# Spokes
for i in range(6):
    angle = i * 60
    wheel = wheel.union(
        cq.Workplane("XY")
        .polarArray(20, angle, angle, 1)
        .rect(30, 8)
        .extrude(wheel_width)
    )

cq.exporters.export(wheel, "custom_02_wheel.step")
print("   ✓ Wheel complete")

# 3. HC-SR04 Ultrasonic Sensor Mount
print("3. Creating ultrasonic sensor adjustable mount...")
# HC-SR04: 45mm wide, mounting holes 40mm apart
sensor_mount = (
    cq.Workplane("XY")
    .rect(55, 30)
    .extrude(3)
)

# Sensor mounting holes
sensor_mount = (
    sensor_mount.faces(">Z")
    .workplane()
    .pushPoints([(-20, 0), (20, 0)])
    .hole(2)
)

# Base mounting slots (adjustable)
sensor_mount = (
    sensor_mount.faces(">Z")
    .workplane()
    .pushPoints([(0, -10), (0, 10)])
    .slot2D(20, 4, 0)
    .cutThruAll()
)

# Tilt adjustment wing
sensor_mount = sensor_mount.union(
    cq.Workplane("XZ")
    .workplane(offset=-27.5)
    .rect(3, 20)
    .extrude(55)
)

cq.exporters.export(sensor_mount, "custom_03_ultrasonic_mount.step")
print("   ✓ Ultrasonic mount complete")

# 4. Servo Horn Adapter
print("4. Creating universal servo horn adapter...")
servo_adapter = (
    cq.Workplane("XY")
    .circle(15)
    .extrude(4)
)

# Servo spline hole (approximate)
servo_adapter = servo_adapter.faces(">Z").circle(3.5).cutThruAll()

# Radial mounting holes
servo_adapter = (
    servo_adapter.faces(">Z")
    .workplane()
    .polarArray(10, 0, 360, 4)
    .hole(2)
)

# Additional mounting pattern
servo_adapter = (
    servo_adapter.faces(">Z")
    .workplane()
    .polarArray(6, 45, 360, 4)
    .hole(2)
)

cq.exporters.export(servo_adapter, "custom_04_servo_adapter.step")
print("   ✓ Servo adapter complete")

# 5. Modular Connection Plate
print("5. Creating modular connection plate...")
connector = (
    cq.Workplane("XY")
    .rect(60, 40)
    .extrude(5)
    .edges("|Z")
    .fillet(3)
)

# Grid of M3 mounting holes (10mm spacing)
for x in range(-25, 26, 10):
    for y in range(-15, 16, 10):
        connector = (
            connector.faces(">Z")
            .workplane()
            .center(x, y)
            .hole(3.2)
        )

cq.exporters.export(connector, "custom_05_connector_plate.step")
print("   ✓ Connector plate complete")

# 6. Bearing Pillow Block
print("6. Creating bearing pillow block...")
# For 608 bearing (22mm OD, 8mm ID, 7mm thick)
pillow_block = (
    cq.Workplane("XY")
    .rect(40, 35)
    .extrude(25)
)

# Bearing pocket
pillow_block = (
    pillow_block.faces(">Y")
    .workplane()
    .center(0, 12.5)
    .hole(22, 7)
)

# Through hole for shaft
pillow_block = (
    pillow_block.faces(">Y")
    .workplane()
    .center(0, 12.5)
    .hole(9)
)

# Mounting holes
pillow_block = (
    pillow_block.faces("<Z")
    .workplane()
    .rect(30, 25, forConstruction=True)
    .vertices()
    .hole(4)
)

cq.exporters.export(pillow_block, "custom_06_pillow_block.step")
print("   ✓ Pillow block complete")

print("\n" + "="*60)
print("✅ Custom Components Designed Successfully!")
print("="*60)
print("\nComponents created based on specifications:")
print("1. NEMA 17 stepper motor mount (42.3mm, 31mm holes)")
print("2. 80mm wheel with hex hub")
print("3. HC-SR04 ultrasonic sensor mount (adjustable)")
print("4. Universal servo horn adapter")
print("5. Modular connection plate (10mm grid)")
print("6. 608 bearing pillow block")
print("\nAll components are parametric and manufacturing-ready!")
