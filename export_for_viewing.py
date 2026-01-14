#!/usr/bin/env python3
"""
Export CadQuery model to HTML for viewing
"""

import cadquery as cq

# Recreate the gripper assembly
class RobotGripper:
    def __init__(self, finger_length=60, finger_width=15, finger_thickness=8):
        self.finger_length = finger_length
        self.finger_width = finger_width
        self.finger_thickness = finger_thickness
        self.servo_mount_width = 40
        self.servo_mount_height = 30
        
    def create_finger(self):
        finger = (
            cq.Workplane("XY")
            .rect(self.finger_width, self.finger_length)
            .extrude(self.finger_thickness)
            .edges(">Y")
            .fillet(self.finger_width/3)
            .edges("|Z")
            .chamfer(1)
        )
        return finger
    
    def create_servo_mount(self):
        mount = (
            cq.Workplane("XY")
            .rect(self.servo_mount_width, self.servo_mount_height)
            .extrude(self.finger_thickness * 2.5)
            .faces(">Z")
            .workplane(offset=-5)
            .rect(23, 12.5)
            .cutBlind(-20)
        )
        return mount
    
    def create_simple_assembly(self):
        # Simplified assembly for viewing
        mount = self.create_servo_mount()
        finger1 = self.create_finger().translate((20, 30, 10))
        finger2 = self.create_finger().translate((-20, 30, 10))
        
        # Rotate fingers slightly
        finger1 = finger1.rotate((20, 15, 10), (0, 0, 1), -15)
        finger2 = finger2.rotate((-20, 15, 10), (0, 0, 1), 15)
        
        return mount.add(finger1).add(finger2)

# Create the gripper
gripper = RobotGripper()
model = gripper.create_simple_assembly()

# Export to various formats for viewing
print("Exporting gripper for viewing...")
cq.exporters.export(model, "gripper_to_view.step")
cq.exporters.export(model, "gripper_to_view.stl")

# Also export the mobile robot chassis assembly
print("Exporting robot chassis assembly...")
chassis = (
    cq.Workplane("XY")
    .rect(250, 180)
    .extrude(5)
    .edges("|Z")
    .fillet(15)
    .faces(">Z")
    .workplane()
    .pushPoints([(-75, 0), (75, 0)])
    .slot2D(50, 10, 90)
    .cutThruAll()
    .faces(">Z")
    .workplane()
    .rect(200, 140, forConstruction=True)
    .vertices()
    .hole(4)
)

# Add visual wheels
wheel_left = (
    cq.Workplane("YZ")
    .circle(35)
    .extrude(25)
    .translate((-90, 0, 5))
)

wheel_right = wheel_left.translate((180, 0, 0))

full_chassis = chassis.add(wheel_left).add(wheel_right)
cq.exporters.export(full_chassis, "robot_chassis_to_view.step")
cq.exporters.export(full_chassis, "robot_chassis_to_view.stl")

print("\nFiles created for viewing:")
print("- gripper_to_view.step")
print("- gripper_to_view.stl") 
print("- robot_chassis_to_view.step")
print("- robot_chassis_to_view.stl")
print("\nYou can now:")
print("1. Upload to https://3dviewer.net/")
print("2. Open in any CAD software")
print("3. View in online STL viewers")
