#!/usr/bin/env python3
"""
Complete 3-DOF Robot Arm Design
A fully parametric robot arm with base, shoulder, elbow joints
"""

import cadquery as cq
import math

class RobotArm:
    """Complete 3-DOF robot arm generator"""
    
    def __init__(self):
        # Arm dimensions
        self.base_diameter = 100
        self.base_height = 30
        self.link1_length = 150
        self.link2_length = 120
        self.link_width = 40
        self.link_thickness = 20
        
        # Joint specifications
        self.servo_width = 40
        self.servo_height = 20
        self.servo_mount_thickness = 38
        
        # Hardware
        self.bearing_od = 22  # 608 bearing
        self.bearing_thickness = 7
        self.shaft_diameter = 8
        
    def create_base(self):
        """Create rotating base with servo mount"""
        # Main base
        base = (
            cq.Workplane("XY")
            .circle(self.base_diameter/2)
            .extrude(self.base_height)
        )
        
        # Hollow center for servo
        base = (
            base.faces(">Z")
            .workplane(offset=-10)
            .rect(self.servo_width, self.servo_height)
            .cutBlind(-self.servo_height)
        )
        
        # Bearing seat on top
        base = (
            base.faces(">Z")
            .hole(self.bearing_od, self.bearing_thickness)
        )
        
        # Mounting holes
        base = (
            base.faces("<Z")
            .workplane()
            .polarArray(self.base_diameter * 0.8 / 2, 0, 360, 6)
            .hole(4)
        )
        
        # Cable access
        base = (
            base.faces(">X")
            .workplane()
            .center(0, -self.base_height/2 + 10)
            .rect(20, 15)
            .cutThruAll()
        )
        
        return base
    
    def create_link(self, length, name="link"):
        """Create a robot arm link"""
        # Main body with weight reduction
        link = (
            cq.Workplane("XY")
            .rect(length, self.link_width)
            .extrude(self.link_thickness)
        )
        
        # Round the ends
        link = (
            link.edges("|Z and >>X")
            .fillet(self.link_width/2 - 0.1)
            .edges("|Z and <<X")
            .fillet(self.link_width/2 - 0.1)
        )
        
        # Joint holes at ends
        link = (
            link.faces(">Z")
            .workplane()
            .center(-length/2 + self.link_width/2, 0)
            .hole(self.bearing_od)
            .center(length - self.link_width, 0)
            .hole(self.bearing_od)
        )
        
        # Weight reduction cutouts
        cutout_count = int(length / 40) - 1
        if cutout_count > 0:
            spacing = (length - 2 * self.link_width) / (cutout_count + 1)
            for i in range(cutout_count):
                x_pos = -length/2 + self.link_width + spacing * (i + 1)
                link = (
                    link.faces(">Z")
                    .workplane()
                    .center(x_pos, 0)
                    .rect(25, self.link_width - 16)
                    .cutThruAll()
                )
        
        # Servo mount on bottom of joint end
        link = (
            link.faces("<Z")
            .workplane()
            .center(length/2 - self.link_width/2, 0)
            .rect(self.servo_mount_thickness, self.servo_width)
            .extrude(self.servo_height + 5)
        )
        
        # Servo cavity
        servo_mount_x = length/2 - self.link_width/2
        link = (
            link.faces("<X")
            .workplane()
            .center(0, -(self.servo_height + 5)/2)
            .rect(self.servo_width, self.servo_height)
            .cutBlind(self.servo_mount_thickness - 5)
        )
        
        return link
    
    def create_gripper_mount(self):
        """Create end effector mounting plate"""
        mount = (
            cq.Workplane("XY")
            .circle(self.link_width/2)
            .extrude(10)
        )
        
        # Center hole for gripper servo
        mount = mount.faces(">Z").hole(8)
        
        # Gripper mounting pattern
        mount = (
            mount.faces(">Z")
            .workplane()
            .polarArray(15, 0, 360, 4)
            .hole(3)
        )
        
        # Connection to last link
        mount = (
            mount.faces("<Z")
            .workplane()
            .rect(self.bearing_od + 10, self.link_width)
            .extrude(15)
        )
        
        # Bearing seat
        mount = (
            mount.faces("<Z")
            .hole(self.bearing_od, self.bearing_thickness)
        )
        
        return mount
    
    def create_joint_bracket(self):
        """Create bracket for joint connections"""
        bracket = (
            cq.Workplane("XY")
            .rect(self.link_width + 20, self.link_width)
            .extrude(5)
        )
        
        # Bearing mounting
        bracket = (
            bracket.faces(">Z")
            .workplane()
            .hole(self.bearing_od + 0.2)  # Slight clearance
        )
        
        # Mounting holes
        bracket = (
            bracket.faces(">Z")
            .workplane()
            .rect(self.link_width + 10, self.link_width - 10, forConstruction=True)
            .vertices()
            .hole(3)
        )
        
        # Round corners
        bracket = bracket.edges("|Z").fillet(3)
        
        return bracket
    
    def create_full_assembly(self):
        """Create visualization of complete arm"""
        # This is a simplified assembly for visualization
        base = self.create_base()
        link1 = self.create_link(self.link1_length, "link1")
        link2 = self.create_link(self.link2_length, "link2")
        gripper_mount = self.create_gripper_mount()
        
        # Position link1 (shoulder)
        link1 = link1.rotate((0, 0, 0), (0, 1, 0), 90)
        link1 = link1.translate((0, 0, self.base_height + 20))
        
        # Position link2 (elbow) 
        link2 = link2.rotate((0, 0, 0), (0, 1, 0), 90)
        link2 = link2.translate((0, 0, self.base_height + 20 + self.link1_length - 20))
        link2 = link2.rotate((0, 0, self.base_height + 20 + self.link1_length - 20), 
                           (0, 1, 0), -30)  # Bent elbow
        
        # Position gripper mount
        gripper_mount = gripper_mount.rotate((0, 0, 0), (0, 1, 0), 90)
        gripper_mount = gripper_mount.translate((0, 0, 
                                               self.base_height + 20 + 
                                               self.link1_length + 
                                               self.link2_length - 40))
        
        # Combine all parts
        assembly = base.add(link1).add(link2).add(gripper_mount)
        
        return assembly

# Create the robot arm
print("Creating 3-DOF Robot Arm Design...")
arm = RobotArm()

# Export individual components
print("\nExporting individual components:")

print("- Base with servo mount...")
cq.exporters.export(arm.create_base(), "robot_arm_01_base.step")

print("- Link 1 (shoulder to elbow)...")
cq.exporters.export(arm.create_link(arm.link1_length, "link1"), "robot_arm_02_link1.step")

print("- Link 2 (elbow to wrist)...")
cq.exporters.export(arm.create_link(arm.link2_length, "link2"), "robot_arm_03_link2.step")

print("- Gripper mounting plate...")
cq.exporters.export(arm.create_gripper_mount(), "robot_arm_04_gripper_mount.step")

print("- Joint bracket...")
cq.exporters.export(arm.create_joint_bracket(), "robot_arm_05_joint_bracket.step")

print("\nCreating full assembly visualization...")
cq.exporters.export(arm.create_full_assembly(), "robot_arm_06_full_assembly.step")

# Also export STL files for 3D printing
print("\nExporting STL files for 3D printing:")
cq.exporters.export(arm.create_base(), "robot_arm_01_base.stl")
cq.exporters.export(arm.create_link(arm.link1_length), "robot_arm_02_link1.stl")
cq.exporters.export(arm.create_link(arm.link2_length), "robot_arm_03_link2.stl")

print("\n" + "="*60)
print("✅ 3-DOF Robot Arm Design Complete!")
print("="*60)
print("\nSpecifications:")
print(f"- Base diameter: {arm.base_diameter}mm")
print(f"- Link 1 length: {arm.link1_length}mm")
print(f"- Link 2 length: {arm.link2_length}mm")
print(f"- Total reach: ~{arm.link1_length + arm.link2_length}mm")
print(f"- Uses standard 608 bearings (22x8x7mm)")
print(f"- Designed for standard servo motors")
print("\nFiles created:")
print("- Individual components (STEP format)")
print("- Assembly visualization")
print("- 3D printing files (STL format)")
print("\nReady for prototyping!")
