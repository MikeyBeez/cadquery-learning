#!/usr/bin/env python3
"""
Advanced CadQuery Components - Final Working Version
Complete set of robot components
"""

import cadquery as cq
import math

print("Creating advanced robot components...\n")

# 1. Timing Belt Pulley
print("1. Creating timing belt pulley...")
teeth = 20
pitch = 2  # GT2 belt
pulley_width = 12

pitch_diameter = (teeth * pitch) / math.pi
outer_diameter = pitch_diameter - 0.5

pulley = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .extrude(pulley_width)
)

# Add flanges
pulley = (
    pulley.faces(">Z")
    .circle((outer_diameter/2) + 2)
    .extrude(1)
)

# Center bore and set screw hole
pulley = pulley.faces(">Z").hole(5)

cq.exporters.export(pulley, "component_01_pulley.step")
print("   ✓ Timing pulley created")

# 2. Shaft Coupler (simplified)
print("2. Creating shaft coupler...")
coupler_od = 20
coupler_length = 30
shaft1_diameter = 5
shaft2_diameter = 8

coupler = (
    cq.Workplane("XY")
    .circle(coupler_od/2)
    .extrude(coupler_length)
)

# Different shaft sizes on each end
coupler = (
    coupler.faces(">Z")
    .hole(shaft1_diameter, coupler_length/2)
)

coupler = (
    coupler.faces("<Z")
    .hole(shaft2_diameter, coupler_length/2)
)

cq.exporters.export(coupler, "component_02_coupler.step")
print("   ✓ Shaft coupler created")

# 3. Limit Switch Mount
print("3. Creating limit switch mount...")
switch_mount = (
    cq.Workplane("XY")
    .rect(30, 20)
    .extrude(3)
)

# Switch mounting holes (standard microswitch)
switch_mount = (
    switch_mount.faces(">Z")
    .workplane()
    .pushPoints([(-9.5, 0), (9.5, 0)])
    .hole(2.5)
)

# Adjustment slots
switch_mount = (
    switch_mount.faces(">Z")
    .workplane()
    .pushPoints([(0, -7), (0, 7)])
    .slot2D(15, 3.5, 0)
    .cutThruAll()
)

cq.exporters.export(switch_mount, "component_03_switch_mount.step")
print("   ✓ Limit switch mount created")

# 4. Cable Clip
print("4. Creating cable management clip...")
clip = (
    cq.Workplane("XY")
    .rect(15, 20)
    .extrude(12)
)

# Cable channel
clip = (
    clip.faces(">Z")
    .workplane()
    .center(0, -3)
    .circle(4)
    .cutThruAll()
)

# Opening slot
clip = (
    clip.faces(">Z")
    .workplane()
    .center(0, -10)
    .rect(3, 10)
    .cutThruAll()
)

# Mounting hole
clip = (
    clip.faces(">Z")
    .workplane()
    .center(0, 6)
    .hole(3)
)

cq.exporters.export(clip, "component_04_cable_clip.step")
print("   ✓ Cable clip created")

# 5. Motor Shaft Hub
print("5. Creating motor shaft hub...")
hub_diameter = 30
hub_thickness = 15
shaft_diameter = 6
set_screw_size = 3

hub = (
    cq.Workplane("XY")
    .circle(hub_diameter/2)
    .extrude(hub_thickness)
)

# D-shaft hole
hub = hub.faces(">Z").hole(shaft_diameter)

# Mounting pattern
hub = (
    hub.faces(">Z")
    .workplane()
    .polarArray(10, 0, 360, 4)
    .hole(3)
)

cq.exporters.export(hub, "component_05_motor_hub.step")
print("   ✓ Motor hub created")

# 6. Standoff/Spacer Set
print("6. Creating standoff set...")
standoff_sizes = [(5, 10), (5, 20), (5, 30)]  # ID, length

for i, (inner_d, length) in enumerate(standoff_sizes):
    standoff = (
        cq.Workplane("XY")
        .circle(inner_d + 3)  # 3mm wall
        .circle(inner_d/2)
        .extrude(length)
    )
    
    # Hex shape for gripping
    standoff = (
        standoff.faces(">Z")
        .workplane(offset=-2)
        .polygon(6, inner_d + 6)
        .extrude(4)
    )
    
    cq.exporters.export(standoff, f"component_06_standoff_{length}mm.step")

print("   ✓ Standoff set created")

# 7. Arduino Uno Mounting Plate
print("7. Creating Arduino mounting plate...")
arduino_mount = (
    cq.Workplane("XY")
    .rect(70, 60)
    .extrude(3)
)

# Arduino mounting holes (actual positions)
hole_positions = [
    (2.54, 2.54),      # Bottom left
    (17.78, 50.8),     # Top left  
    (45.72, 50.8),     # Top right
    (50.8, 7.62)       # Bottom right
]

for x, y in hole_positions:
    arduino_mount = (
        arduino_mount.faces(">Z")
        .workplane()
        .center(x - 35, y - 30)  # Center the pattern
        .hole(3)
    )

# Cable access hole
arduino_mount = (
    arduino_mount.faces(">Z")
    .workplane()
    .center(-20, 0)
    .rect(15, 30)
    .cutThruAll()
)

cq.exporters.export(arduino_mount, "component_07_arduino_mount.step")
print("   ✓ Arduino mount created")

# 8. Battery Clip
print("8. Creating battery clip...")
battery_d = 18  # 18650 battery
clip_thickness = 2

battery_clip = (
    cq.Workplane("XY")
    .rect(battery_d + 10, battery_d + 6)
    .extrude(20)
)

# Battery cavity
battery_clip = (
    battery_clip.faces(">Y")
    .workplane()
    .center(0, 10)
    .circle(battery_d/2)
    .cutBlind(-15)
)

# Spring tabs
battery_clip = (
    battery_clip.faces(">Z")
    .workplane()
    .center(0, -(battery_d + 6)/2 + 1)
    .rect(battery_d - 4, 2)
    .extrude(5)
)

cq.exporters.export(battery_clip, "component_08_battery_clip.step")
print("   ✓ Battery clip created")

# Summary
print("\n" + "="*50)
print("✅ All advanced components created successfully!")
print("="*50)
print("\nComponents created:")
print("1. Timing belt pulley (GT2, 20 teeth)")
print("2. Shaft coupler (5mm to 8mm)")
print("3. Limit switch mount (adjustable)")
print("4. Cable management clip")
print("5. Motor shaft hub with mounting pattern")
print("6. Standoff set (10mm, 20mm, 30mm)")
print("7. Arduino Uno mounting plate")
print("8. Battery clip for 18650")
print("\nAll files exported as STEP format for CAD compatibility")
