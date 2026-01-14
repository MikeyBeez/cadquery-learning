#!/usr/bin/env python3
"""
Complete Mobile Robot Chassis Design
A parametric differential drive robot chassis
"""

import cadquery as cq

class MobileRobotChassis:
    """Complete mobile robot chassis generator"""
    
    def __init__(self):
        # Chassis dimensions
        self.chassis_length = 250
        self.chassis_width = 180
        self.chassis_thickness = 5
        self.wheel_base = 150  # Distance between wheels
        
        # Wheel specifications
        self.wheel_diameter = 70
        self.wheel_width = 25
        self.motor_diameter = 37
        
        # Component spaces
        self.battery_length = 65
        self.battery_diameter = 18
        self.controller_length = 53  # Arduino Uno size
        self.controller_width = 68
        
    def create_chassis_base(self):
        """Create the main chassis plate"""
        # Base plate
        chassis = (
            cq.Workplane("XY")
            .rect(self.chassis_length, self.chassis_width)
            .extrude(self.chassis_thickness)
        )
        
        # Round corners for aesthetics and safety
        chassis = chassis.edges("|Z").fillet(15)
        
        # Motor mounting slots (elongated for adjustment)
        motor_y = self.wheel_base / 2
        chassis = (
            chassis.faces(">Z")
            .workplane()
            .pushPoints([(-motor_y, 0), (motor_y, 0)])
            .slot2D(50, 10, 90)  # 50mm long slots
            .cutThruAll()
        )
        
        # Controller mounting holes
        chassis = (
            chassis.faces(">Z")
            .workplane()
            .center(0, 40)
            .rect(45, 58, forConstruction=True)
            .vertices()
            .hole(3)
        )
        
        # Battery compartment cutout
        chassis = (
            chassis.faces(">Z")
            .workplane()
            .center(0, -30)
            .rect(self.battery_diameter * 2 + 10, self.battery_length + 10)
            .cutThruAll()
        )
        
        # Sensor mounting holes (front)
        chassis = (
            chassis.faces(">Z")
            .workplane()
            .center(0, self.chassis_width/2 - 20)
            .rarray(40, 1, 2, 1)
            .hole(3)
        )
        
        # Cable management holes
        for x in [-40, 0, 40]:
            for y in [-60, 0, 60]:
                if not (x == 0 and y == -30):  # Avoid battery area
                    chassis = (
                        chassis.faces(">Z")
                        .workplane()
                        .center(x, y)
                        .hole(6)
                    )
        
        return chassis
    
    def create_motor_bracket(self):
        """Create motor mounting bracket"""
        bracket = (
            cq.Workplane("XY")
            .rect(60, 50)
            .extrude(30)
        )
        
        # Motor cavity
        bracket = (
            bracket.faces(">X")
            .workplane()
            .center(0, 15)
            .hole(self.motor_diameter)
        )
        
        # Mounting slots
        bracket = (
            bracket.faces("<Z")
            .workplane()
            .rarray(45, 35, 2, 2)
            .slot2D(8, 4)
            .cutThruAll()
        )
        
        # Wire passage
        bracket = (
            bracket.faces(">Y")
            .workplane()
            .center(0, 10)
            .hole(8)
        )
        
        return bracket
    
    def create_caster_mount(self):
        """Create ball caster mount"""
        mount = (
            cq.Workplane("XY")
            .circle(20)
            .extrude(10)
        )
        
        # Ball cavity
        mount = (
            mount.faces(">Z")
            .workplane()
            .hole(16)
        )
        
        # Mounting holes
        mount = (
            mount.faces(">Z")
            .workplane()
            .polarArray(15, 0, 360, 3)
            .hole(3)
        )
        
        return mount
    
    def create_sensor_tower(self):
        """Create adjustable sensor mounting tower"""
        # Base
        tower = (
            cq.Workplane("XY")
            .rect(50, 30)
            .extrude(5)
        )
        
        # Vertical support
        tower = tower.union(
            cq.Workplane("XY")
            .center(0, -10)
            .rect(10, 10)
            .extrude(60)
        )
        
        # Sensor platform
        platform = (
            cq.Workplane("XY")
            .workplane(offset=60)
            .rect(50, 40)
            .extrude(3)
        )
        
        # Tilt adjustment slot
        platform = (
            platform.faces(">X")
            .workplane()
            .center(0, -15)
            .slot2D(20, 4, 90)
            .cutThruAll()
        )
        
        tower = tower.union(platform)
        
        # Mounting holes in base
        tower = (
            tower.faces("<Z")
            .workplane()
            .rarray(40, 1, 2, 1)
            .hole(3)
        )
        
        return tower
    
    def create_assembly_guide(self):
        """Create a visualization of the complete robot"""
        # This is a simplified representation for visualization
        # Real assembly would involve proper constraints
        
        chassis = self.create_chassis_base()
        
        # Add visual representations of components
        # Motors (cylinders)
        motor_left = (
            cq.Workplane("YZ")
            .center(0, 15)
            .circle(self.motor_diameter/2)
            .extrude(50)
            .translate((-self.wheel_base/2, -self.chassis_length/2 + 50, 0))
        )
        
        motor_right = motor_left.translate((self.wheel_base, 0, 0))
        
        # Wheels (cylinders)
        wheel_left = (
            cq.Workplane("YZ")
            .circle(self.wheel_diameter/2)
            .extrude(self.wheel_width)
            .translate((-self.wheel_base/2, -self.chassis_length/2 + 50, 0))
            .translate((-self.wheel_width - 5, 0, 0))
        )
        
        wheel_right = wheel_left.translate((self.wheel_base + 2*self.wheel_width + 10, 0, 0))
        
        # Combine visualization
        assembly = chassis.add(motor_left).add(motor_right).add(wheel_left).add(wheel_right)
        
        return assembly

# Create robot chassis
print("Creating mobile robot chassis components...")
robot = MobileRobotChassis()

# Export individual components
print("Exporting chassis base...")
cq.exporters.export(robot.create_chassis_base(), "robot_chassis_base.step")

print("Exporting motor bracket...")
cq.exporters.export(robot.create_motor_bracket(), "robot_motor_bracket.step")

print("Exporting caster mount...")
cq.exporters.export(robot.create_caster_mount(), "robot_caster_mount.step")

print("Exporting sensor tower...")
cq.exporters.export(robot.create_sensor_tower(), "robot_sensor_tower.step")

print("Creating assembly visualization...")
cq.exporters.export(robot.create_assembly_guide(), "robot_assembly_visual.step")

# Also export STL files for 3D printing
print("\nExporting STL files for 3D printing...")
cq.exporters.export(robot.create_chassis_base(), "robot_chassis_base.stl")
cq.exporters.export(robot.create_motor_bracket(), "robot_motor_bracket.stl")

print("\n✅ Mobile robot chassis created successfully!")
print("\nComponents created:")
print("- Main chassis plate with mounting points")
print("- Motor brackets (need 2)")
print("- Ball caster mount")
print("- Adjustable sensor tower")
print("- Assembly visualization")
print("\nReady for 3D printing or CNC manufacturing!")
