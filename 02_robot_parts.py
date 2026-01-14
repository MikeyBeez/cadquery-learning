#!/usr/bin/env python3
"""
CadQuery Robot Parts Examples
Creating parametric robot components
"""

import cadquery as cq

# Example 1: Motor Mount Bracket
print("Creating motor mount bracket...")
motor_diameter = 37
motor_length = 50
mounting_holes_spacing = 31
bracket_thickness = 5
bracket_width = 50
bracket_height = 60

motor_mount = (
    cq.Workplane("XY")
    .box(bracket_width, bracket_height, bracket_thickness)
    .faces(">Z")
    .workplane()
    # Main motor hole
    .hole(motor_diameter)
    # Mounting holes in corners
    .faces(">Z")
    .workplane()
    .rect(mounting_holes_spacing, mounting_holes_spacing, forConstruction=True)
    .vertices()
    .hole(3.2)  # M3 screw holes
    # Fillet edges for strength
    .edges("|Z")
    .fillet(2.0)
)
cq.exporters.export(motor_mount, "robot_motor_mount.step")

# Example 2: Wheel Hub
print("Creating wheel hub...")
hub_diameter = 30
hub_thickness = 10
shaft_diameter = 6  # For 6mm motor shaft
set_screw_diameter = 3

wheel_hub = (
    cq.Workplane("XY")
    .circle(hub_diameter/2)
    .extrude(hub_thickness)
    # Shaft hole
    .faces(">Z")
    .workplane()
    .hole(shaft_diameter)
    # Set screw hole from the side
    .faces(">X")
    .workplane()
    .center(0, hub_thickness/2)
    .hole(set_screw_diameter)
)
cq.exporters.export(wheel_hub, "robot_wheel_hub.step")

# Example 3: Servo Horn Adapter
print("Creating servo horn adapter...")
servo_horn_diameter = 20
adapter_thickness = 4
screw_circle_diameter = 14

servo_adapter = (
    cq.Workplane("XY")
    .circle(servo_horn_diameter/2)
    .extrude(adapter_thickness)
    # Center hole for servo spline
    .faces(">Z")
    .hole(7)  # Standard servo spline is about 7mm
)
cq.exporters.export(servo_adapter, "robot_servo_adapter.step")

# Example 4: Simple Battery Holder
print("Creating battery holder...")
battery_diameter = 18  # 18650 battery
battery_length = 65
wall_thickness = 2

battery_holder = (
    cq.Workplane("XY")
    .rect(battery_diameter + 2*wall_thickness, 
          battery_length + 2*wall_thickness)
    .extrude(battery_diameter/2 + wall_thickness)
    # Hollow out for battery
    .faces(">Z")
    .shell(-wall_thickness)
)
cq.exporters.export(battery_holder, "robot_battery_holder.step")

# Example 5: Sensor Mount (Ultrasonic)
print("Creating ultrasonic sensor mount...")
sensor_width = 45
sensor_height = 20
sensor_hole_spacing = 40
sensor_hole_diameter = 2
mount_thickness = 3

sensor_mount = (
    cq.Workplane("XY")
    .rect(sensor_width + 10, sensor_height + 10)
    .extrude(mount_thickness)
    # Sensor mounting holes
    .faces(">Z")
    .workplane()
    .pushPoints([(-sensor_hole_spacing/2, 0), (sensor_hole_spacing/2, 0)])
    .hole(sensor_hole_diameter)
)
cq.exporters.export(sensor_mount, "robot_sensor_mount.step")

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
    # Motor mounting holes (left and right)
    .faces(">Z")
    .workplane()
    .pushPoints([(-motor_spacing/2, 0), (motor_spacing/2, 0)])
    .cboreHole(6, 10, 3)  # Counterbored holes for motor shafts
    # Corner mounting holes
    .faces(">Z")
    .workplane()
    .rect(base_length - 20, base_width - 20, forConstruction=True)
    .vertices()
    .hole(4)
    # Rounded corners
    .edges("|Z")
    .fillet(10)
)
cq.exporters.export(base_plate, "robot_base_plate.step")

print("\nAll robot parts created successfully!")
print("Files created:")
print("- robot_motor_mount.step")
print("- robot_wheel_hub.step") 
print("- robot_servo_adapter.step")
print("- robot_battery_holder.step")
print("- robot_sensor_mount.step")
print("- robot_base_plate.step")
