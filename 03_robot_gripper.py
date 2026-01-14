#!/usr/bin/env python3
"""
Parametric Robot Gripper Design
A fully parametric gripper that can be customized for different applications
"""

import cadquery as cq
import math

class RobotGripper:
    """Parametric robot gripper generator"""
    
    def __init__(self, 
                 finger_length=60,
                 finger_width=15, 
                 finger_thickness=8,
                 servo_mount_width=40,
                 servo_mount_height=30,
                 servo_shaft_diameter=6,
                 grip_angle=30):
        self.finger_length = finger_length
        self.finger_width = finger_width
        self.finger_thickness = finger_thickness
        self.servo_mount_width = servo_mount_width
        self.servo_mount_height = servo_mount_height
        self.servo_shaft_diameter = servo_shaft_diameter
        self.grip_angle = grip_angle
        
    def create_finger(self):
        """Create a single gripper finger"""
        # Basic finger shape
        finger = (
            cq.Workplane("XY")
            .rect(self.finger_width, self.finger_length)
            .extrude(self.finger_thickness)
        )
        
        # Add pivot hole at base
        finger = (
            finger.faces(">Z")
            .workplane()
            .center(0, -self.finger_length/2 + self.finger_width/2)
            .hole(self.servo_shaft_diameter)
        )
        
        # Add grip texture (small grooves)
        for i in range(3):
            y_pos = self.finger_length/2 - 10 - (i * 8)
            finger = (
                finger.faces(">X")
                .workplane()
                .center(y_pos, self.finger_thickness/2)
                .rect(4, self.finger_thickness - 2)
                .cutBlind(-2)
            )
        
        # Round the tip
        finger = finger.edges(">Y").fillet(self.finger_width/3)
        
        # Chamfer edges for safety
        finger = finger.edges("|Z").chamfer(1)
        
        return finger
    
    def create_servo_mount(self):
        """Create the servo mounting base"""
        # Main body
        mount = (
            cq.Workplane("XY")
            .rect(self.servo_mount_width, self.servo_mount_height)
            .extrude(self.finger_thickness * 2.5)
        )
        
        # Servo cavity
        mount = (
            mount.faces(">Z")
            .workplane(offset=-5)
            .rect(23, 12.5)  # Standard micro servo size
            .cutBlind(-20)
        )
        
        # Shaft holes for fingers
        mount = (
            mount.faces(">Y")
            .workplane()
            .center(-self.servo_mount_width/4, self.finger_thickness * 1.25)
            .hole(self.servo_shaft_diameter)
            .center(self.servo_mount_width/2, 0)
            .hole(self.servo_shaft_diameter)
        )
        
        # Mounting holes
        mount = (
            mount.faces("<Z")
            .workplane()
            .rect(self.servo_mount_width - 10, self.servo_mount_height - 10, forConstruction=True)
            .vertices()
            .hole(3)
        )
        
        return mount
    
    def create_linkage(self):
        """Create linkage arm for finger actuation"""
        linkage_length = 25
        
        linkage = (
            cq.Workplane("XY")
            .rect(8, linkage_length)
            .extrude(4)
        )
        
        # Pivot holes
        linkage = (
            linkage.faces(">Z")
            .workplane()
            .pushPoints([(0, -linkage_length/2 + 4), (0, linkage_length/2 - 4)])
            .hole(3)
        )
        
        # Round ends
        linkage = linkage.edges("|Z").fillet(3.5)
        
        return linkage
    
    def assemble(self):
        """Create the complete gripper assembly"""
        # Create components
        finger1 = self.create_finger()
        finger2 = self.create_finger()
        mount = self.create_servo_mount()
        linkage1 = self.create_linkage()
        linkage2 = self.create_linkage()
        
        # Position fingers
        finger1 = finger1.translate((self.servo_mount_width/4, 
                                   self.servo_mount_height/2 + self.finger_length/2 - self.finger_width/2,
                                   self.finger_thickness * 1.25))
        
        finger2 = finger2.translate((-self.servo_mount_width/4,
                                   self.servo_mount_height/2 + self.finger_length/2 - self.finger_width/2, 
                                   self.finger_thickness * 1.25))
        
        # Rotate fingers to show grip position
        pivot_point = (self.servo_mount_width/4, 
                      self.servo_mount_height/2,
                      self.finger_thickness * 1.25)
        finger1 = finger1.rotate(pivot_point, (0, 0, 1), -self.grip_angle/2)
        
        pivot_point2 = (-self.servo_mount_width/4,
                       self.servo_mount_height/2,
                       self.finger_thickness * 1.25)
        finger2 = finger2.rotate(pivot_point2, (0, 0, 1), self.grip_angle/2)
        
        # Combine all parts
        assembly = mount.add(finger1).add(finger2)
        
        return assembly

# Create gripper with default parameters
print("Creating robot gripper with default parameters...")
gripper = RobotGripper()

# Export individual parts
print("Exporting individual components...")
cq.exporters.export(gripper.create_finger(), "gripper_finger.step")
cq.exporters.export(gripper.create_servo_mount(), "gripper_servo_mount.step")
cq.exporters.export(gripper.create_linkage(), "gripper_linkage.step")

# Export assembled gripper
print("Exporting assembled gripper...")
assembly = gripper.assemble()
cq.exporters.export(assembly, "gripper_assembly.step")

# Create a custom gripper with different parameters
print("\nCreating custom gripper (larger, wider grip)...")
large_gripper = RobotGripper(
    finger_length=80,
    finger_width=20,
    grip_angle=45
)
large_assembly = large_gripper.assemble()
cq.exporters.export(large_assembly, "gripper_large_assembly.step")

print("\n✅ Gripper designs created successfully!")
print("Files created:")
print("- gripper_finger.step")
print("- gripper_servo_mount.step") 
print("- gripper_linkage.step")
print("- gripper_assembly.step")
print("- gripper_large_assembly.step")
