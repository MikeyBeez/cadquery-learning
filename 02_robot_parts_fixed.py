#!/usr/bin/env python3
"""
CadQuery Robot Parts Examples - Fixed Version
Creating parametric robot components
"""

import cadquery as cq

# Example 1: Motor Mount Bracket
print("Creating motor mount bracket...")
motor_diameter = 37
mounting_holes_spacing = 31
bracket_thickness = 5
bracket_width = 50
bracket_height = 60

motor_mount = (
    cq.Workplane("XY")
    .box(bracket_width, bracket_height, bracket_thickness)
    .faces(">Z")
    .workplane()
    .hole(motor_diameter)
    .faces(">Z")
    .workplane()
    .rect(mounting_holes_spacing, mounting_holes_spacing, forConstruction=True)
    .vertices()
    .hole(3.2)
    .edges("|Z")
    .fillet(2.0)
)
cq.exporters.export(motor_mount, "robot_motor_mount.step")
print("✓ Motor mount created")

# Example 2: Wheel Hub
print("Creating wheel hub...")
hub_diameter = 30
hub_thickness = 10
shaft_diameter = 6

# Create wheel hub in steps
wheel_hub = cq.Workplane("XY").circle(hub_diameter/2).extrude(hub_thickness)
wheel_hub = wheel_hub.faces(">Z").hole(shaft_diameter)

cq.exporters.export(wheel_hub, "robot_wheel_hub.step")
print("✓ Wheel hub created")

# Example 3: Servo Horn Adapter
print("Creating servo horn adapter...")
servo_horn_diameter = 20
adapter_thickness = 4

servo_adapter = (
    cq.Workplane("XY")
    .circle(servo_horn_diameter/2)
    .extrude(adapter_thickness)
    .faces(">Z")
    .hole(7)
)
cq.exporters.export(servo_adapter, "robot_servo_adapter.step")
print("✓ Servo adapter created")

# Example 4: Battery Holder
print("Creating battery holder...")
battery_diameter = 18
battery_length = 65
wall_thickness = 2

battery_holder = (
    cq.Workplane("XY")
    .rect(battery_diameter + 2*wall_thickness, battery_length + 2*wall_thickness)
    .extrude(battery_diameter/2 + wall_thickness)
    .faces(">Z")
    .shell(-wall_thickness)
)
cq.exporters.export(battery_holder, "robot_battery_holder.step")
print("✓ Battery holder created")

# Example 5: Sensor Mount
print("Creating ultrasonic sensor mount...")
sensor_width = 45
sensor_height = 20
sensor_hole_spacing = 40
mount_thickness = 3

sensor_mount = (
    cq.Workplane("XY")
    .rect(sensor_width + 10, sensor_height + 10)
    .extrude(mount_thickness)
    .faces(">Z")
    .workplane()
    .pushPoints([(-sensor_hole_spacing/2, 0), (sensor_hole_spacing/2, 0)])
    .hole(2)
)
cq.exporters.export(sensor_mount, "robot_sensor_mount.step")
print("✓ Sensor mount created")

# Example 6: Robot Base Plate
print("Creating robot base plate...")
base_length = 200
base_width = 150
base_thickness = 5
motor_spacing = 100

base_plate = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .faces(">Z")
    .workplane()
    .pushPoints([(-motor_spacing/2, 0), (motor_spacing/2, 0)])
    .hole(6)
    .faces(">Z")
    .workplane()
    .rect(base_length - 20, base_width - 20, forConstruction=True)
    .vertices()
    .hole(4)
    .edges("|Z")
    .fillet(10)
)
cq.exporters.export(base_plate, "robot_base_plate.step")
print("✓ Base plate created")

print("\n✅ All robot parts created successfully!")
