#!/usr/bin/env python3
"""
Advanced CadQuery Techniques - Fixed Version
Learning advanced operations for robot design
"""

import cadquery as cq
import math

# Example 1: Text on Surface
print("Creating robot ID plate with text...")

id_plate = (
    cq.Workplane("XY")
    .rect(60, 30)
    .extrude(3)
    .edges("|Z")
    .fillet(2)
)

# Add text (embossed)
id_plate = (
    id_plate.faces(">Z")
    .workplane()
    .text("ROBOT-01", 8, -0.5)  # Text, size, depth (negative for embossed)
)

cq.exporters.export(id_plate, "advanced_01_id_plate.step")
print("✓ ID plate created")

# Example 2: Parametric Gear
print("Creating parametric gear...")

def create_gear(teeth=20, module=2, thickness=10):
    """Create a simple gear profile"""
    pitch_diameter = teeth * module
    outer_diameter = pitch_diameter + 2 * module
    inner_diameter = pitch_diameter - 2.5 * module
    
    # Create base circle
    gear = cq.Workplane("XY").circle(outer_diameter / 2).extrude(thickness)
    
    # Cut tooth gaps (simplified)
    tooth_angle = 360 / teeth
    for i in range(teeth):
        angle = i * tooth_angle
        gear = (
            gear.faces(">Z")
            .workplane()
            .polarArray(pitch_diameter/2, angle, angle + 1, 1)
            .rect(module * 1.5, outer_diameter)
            .cutThruAll()
        )
    
    # Add center hole
    gear = gear.faces(">Z").hole(10)
    
    # Add keyway
    gear = (
        gear.faces(">Z")
        .workplane()
        .center(0, 0)
        .rect(3, 12)
        .cutThruAll()
    )
    
    return gear

gear = create_gear(teeth=24, module=2, thickness=8)
cq.exporters.export(gear, "advanced_02_gear.step")
print("✓ Gear created")

# Example 3: Mecanum Wheel Roller
print("Creating mecanum wheel roller...")

def create_mecanum_roller():
    """Create a 45-degree angled roller for mecanum wheel"""
    # Create barrel shape using revolve
    profile = (
        cq.Workplane("XZ")
        .moveTo(0, 0)
        .lineTo(4, 0)
        .lineTo(6, 2)
        .lineTo(6, 8)
        .lineTo(4, 10)
        .lineTo(0, 10)
        .close()
    )
    
    # Revolve to create roller
    roller = profile.revolve(360, (0, 0, 0), (0, 0, 1))
    
    # Add bearing holes
    roller = (
        roller.faces(">Z")
        .workplane()
        .hole(3)
        .faces("<Z")
        .workplane()
        .hole(3)
    )
    
    return roller

mecanum_roller = create_mecanum_roller()
cq.exporters.export(mecanum_roller, "advanced_03_mecanum_roller.step")
print("✓ Mecanum roller created")

# Example 4: Robot Joint with Bearing Seats
print("Creating robot joint with bearing seats...")

class RobotJoint:
    def __init__(self):
        self.outer_diameter = 50
        self.inner_diameter = 30
        self.height = 40
        self.bearing_od = 22  # 608 bearing
        self.bearing_id = 8
        self.bearing_thickness = 7
        
    def create_housing(self):
        """Create the outer housing"""
        housing = (
            cq.Workplane("XY")
            .circle(self.outer_diameter/2)
            .circle(self.inner_diameter/2)
            .extrude(self.height)
        )
        
        # Bearing seats (top and bottom)
        housing = (
            housing.faces(">Z")
            .workplane()
            .hole(self.bearing_od, self.bearing_thickness)
            .faces("<Z")
            .workplane()
            .hole(self.bearing_od, self.bearing_thickness)
        )
        
        # Mounting holes
        housing = (
            housing.faces(">Z")
            .workplane()
            .polarArray(self.outer_diameter * 0.8 / 2, 0, 360, 4)
            .hole(4)
        )
        
        # Access window
        housing = (
            housing.faces(">X")
            .workplane()
            .center(0, self.height/2)
            .rect(20, 25)
            .cutThruAll()
        )
        
        return housing
    
    def create_rotor(self):
        """Create the inner rotating part"""
        rotor = (
            cq.Workplane("XY")
            .circle(self.inner_diameter/2 - 1)  # Clearance
            .extrude(self.height + 10)
        )
        
        # Shaft sections for bearings
        rotor = (
            rotor.faces(">Z")
            .workplane()
            .circle(self.bearing_id/2)
            .extrude(5)
            .faces("<Z")
            .workplane()
            .circle(self.bearing_id/2)
            .extrude(5)
        )
        
        # Mounting flange
        rotor = (
            rotor.faces(">Z")
            .workplane(offset=-15)
            .circle(35)
            .extrude(3)
        )
        
        # Flange mounting holes
        rotor = (
            rotor.faces(">Z[-2]")
            .workplane()
            .polarArray(25, 0, 360, 6)
            .hole(3)
        )
        
        return rotor

joint = RobotJoint()
cq.exporters.export(joint.create_housing(), "advanced_04_joint_housing.step")
cq.exporters.export(joint.create_rotor(), "advanced_04_joint_rotor.step")
print("✓ Robot joint created")

# Example 5: Cable Chain Link
print("Creating cable chain link...")

def create_chain_link():
    """Create a single cable chain link"""
    # Main body
    link = (
        cq.Workplane("XY")
        .rect(30, 20)
        .extrude(15)
    )
    
    # Hollow center for cables
    link = (
        link.faces(">Z")
        .workplane()
        .rect(24, 14)
        .cutThruAll()
    )
    
    # Pin holes
    link = (
        link.faces(">X")
        .workplane()
        .center(7, 0)
        .hole(4)
        .faces("<X")
        .workplane()
        .center(-7, 0)
        .hole(4, 5)  # Deeper hole for pin
    )
    
    # Rotation limiters
    link = (
        link.faces(">Y")
        .workplane()
        .center(10, 0)
        .rect(5, 10)
        .cutBlind(-5)
        .center(-20, 0)
        .rect(5, 10)
        .cutBlind(-5)
    )
    
    # Round edges
    link = link.edges("|Y").fillet(1)
    
    return link

chain_link = create_chain_link()
cq.exporters.export(chain_link, "advanced_05_chain_link.step")
print("✓ Cable chain link created")

# Example 6: Encoder Wheel
print("Creating optical encoder wheel...")

def create_encoder_wheel(diameter=50, slots=20, thickness=2):
    """Create an optical encoder wheel"""
    # Base disk
    wheel = (
        cq.Workplane("XY")
        .circle(diameter/2)
        .extrude(thickness)
    )
    
    # Center hole
    wheel = wheel.faces(">Z").hole(6)
    
    # Encoder slots
    slot_angle = 360 / slots
    slot_width = (diameter * 0.7 * math.pi / slots) * 0.4  # 40% duty cycle
    
    for i in range(slots):
        angle = i * slot_angle
        wheel = (
            wheel.faces(">Z")
            .workplane()
            .polarArray(diameter * 0.85 / 2, angle, angle + 1, 1)
            .slot2D(diameter * 0.3, slot_width, 0)
            .cutThruAll()
        )
    
    # Index hole
    wheel = (
        wheel.faces(">Z")
        .workplane()
        .center(diameter * 0.4 / 2, 0)
        .hole(2)
    )
    
    return wheel

encoder = create_encoder_wheel(diameter=40, slots=16)
cq.exporters.export(encoder, "advanced_06_encoder_wheel.step")
print("✓ Encoder wheel created")

# Example 7: Timing Belt Pulley
print("Creating timing belt pulley...")

def create_timing_pulley(teeth=20, belt_pitch=5, width=10):
    """Create a timing belt pulley (simplified GT2 profile)"""
    pitch_diameter = (teeth * belt_pitch) / math.pi
    outer_diameter = pitch_diameter - 0.5  # Tooth depth
    
    # Base cylinder
    pulley = (
        cq.Workplane("XY")
        .circle(outer_diameter/2)
        .extrude(width)
    )
    
    # Add flanges
    pulley = (
        pulley.faces(">Z")
        .workplane()
        .circle(outer_diameter/2 + 2)
        .extrude(1)
        .faces("<Z")
        .workplane()
        .circle(outer_diameter/2 + 2)
        .extrude(1)
    )
    
    # Cut tooth grooves (simplified)
    tooth_angle = 360 / teeth
    for i in range(teeth):
        angle = i * tooth_angle
        pulley = (
            pulley.faces(">Z")
            .workplane(offset=-1)
            .polarArray(pitch_diameter/2, angle, angle + 1, 1)
            .rect(1.5, 6)
            .cutBlind(-width)
        )
    
    # Center bore
    pulley = pulley.faces(">Z").hole(5)
    
    # Set screw flat
    pulley = (
        pulley.faces(">X")
        .workplane()
        .center(0, width/2)
        .rect(5, 3)
        .cutBlind(-3)
    )
    
    return pulley

pulley = create_timing_pulley(teeth=16, belt_pitch=2, width=12)
cq.exporters.export(pulley, "advanced_07_timing_pulley.step")
print("✓ Timing pulley created")

print("\n✅ All advanced examples created successfully!")
print("\nAdvanced components created:")
print("- ID plate with text")
print("- Parametric gear")
print("- Mecanum wheel roller")
print("- Robot joint with bearing seats")
print("- Cable chain link")
print("- Optical encoder wheel")
print("- Timing belt pulley")
