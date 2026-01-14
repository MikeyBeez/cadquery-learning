#!/usr/bin/env python3
"""
Advanced CadQuery Techniques - Lofts, Sweeps, and Complex Geometry
Learning advanced operations for robot design
"""

import cadquery as cq
import math

# Example 1: Lofted Shape - Aerodynamic Robot Shell
print("Creating aerodynamic robot shell using loft...")

# Define cross-sections at different heights
base_profile = cq.Workplane("XY").ellipse(80, 60)
mid_profile = cq.Workplane("XY").workplane(offset=30).ellipse(70, 55)
top_profile = cq.Workplane("XY").workplane(offset=60).ellipse(40, 35)

# Create loft between profiles
shell = cq.Workplane("XY").interpPlate([base_profile, mid_profile, top_profile])
shell = shell.shell(-2)  # 2mm wall thickness

cq.exporters.export(shell, "advanced_01_lofted_shell.step")
print("✓ Lofted shell created")

# Example 2: Swept Profile - Cable Guide
print("Creating cable guide using sweep...")

# Create the path for the sweep
path = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(30, 0)
    .threePointArc((40, 10), (30, 20))
    .lineTo(0, 20)
    .close()
)

# Create profile to sweep
profile = (
    cq.Workplane("YZ")
    .circle(3)  # Inner cable diameter
    .circle(5)  # Outer diameter
)

# Sweep the profile along the path
cable_guide = cq.Workplane("XY").sweep(profile, path)
cq.exporters.export(cable_guide, "advanced_02_cable_guide.step")
print("✓ Cable guide created")

# Example 3: Spline-based Cam Profile
print("Creating cam profile for robot joint...")

# Create cam profile using spline
points = []
for i in range(8):
    angle = i * 45 * math.pi / 180
    if i % 2 == 0:
        r = 20
    else:
        r = 15
    points.append((r * math.cos(angle), r * math.sin(angle)))

cam = (
    cq.Workplane("XY")
    .spline(points, includeCurrent=True)
    .close()
    .extrude(10)
    .faces(">Z")
    .hole(8)  # Shaft hole
)

cq.exporters.export(cam, "advanced_03_cam_profile.step")
print("✓ Cam profile created")

# Example 4: Complex Assembly - Omnidirectional Wheel
print("Creating omnidirectional wheel...")

class OmniWheel:
    def __init__(self, diameter=60, width=30, roller_count=8):
        self.diameter = diameter
        self.width = width
        self.roller_count = roller_count
        self.hub_diameter = diameter * 0.6
        
    def create_roller(self):
        """Create a single roller"""
        # Barrel-shaped roller for smooth omnidirectional movement
        roller = (
            cq.Workplane("XZ")
            .moveTo(0, 0)
            .spline([
                (0, 0),
                (2, 1),
                (3, 3),
                (3, 7),
                (2, 9),
                (0, 10)
            ])
            .mirrorX()
            .extrude(self.width/3, both=True)
        )
        
        # Add axle hole
        roller = (
            roller.faces(">Y")
            .workplane()
            .hole(2)
        )
        
        return roller
    
    def create_hub(self):
        """Create the wheel hub"""
        # Main hub body
        hub = (
            cq.Workplane("XY")
            .circle(self.hub_diameter/2)
            .extrude(self.width)
        )
        
        # Central shaft hole
        hub = hub.faces(">Z").hole(6)
        
        # Roller mounting points
        angle_step = 360 / self.roller_count
        for i in range(self.roller_count):
            angle = i * angle_step
            x = (self.diameter/2 - 5) * math.cos(math.radians(angle))
            y = (self.diameter/2 - 5) * math.sin(math.radians(angle))
            
            # Create mounting slot
            hub = (
                hub.faces(">Z")
                .workplane()
                .center(x, y)
                .rect(12, 4)
                .cutThruAll()
            )
        
        # Add spokes for strength
        for i in range(self.roller_count):
            angle = i * angle_step + angle_step/2
            spoke = (
                cq.Workplane("XY")
                .center(0, 0)
                .wedge(self.hub_diameter/2, 0, angle_step/2, angle - angle_step/2, angle + angle_step/2)
                .extrude(self.width)
            )
            hub = hub.union(spoke)
        
        # Lighten the hub with cutouts
        hub = (
            hub.faces(">Z")
            .workplane()
            .polarArray(self.hub_diameter/3, 0, 360, self.roller_count)
            .circle(5)
            .cutThruAll()
        )
        
        return hub
    
    def assemble(self):
        """Create complete omnidirectional wheel"""
        hub = self.create_hub()
        
        # Add rollers around the circumference
        roller = self.create_roller()
        angle_step = 360 / self.roller_count
        
        for i in range(self.roller_count):
            angle = i * angle_step
            positioned_roller = (
                roller
                .rotate((0, 0, 0), (0, 0, 1), angle)
                .translate((
                    (self.diameter/2 - 5) * math.cos(math.radians(angle)),
                    (self.diameter/2 - 5) * math.sin(math.radians(angle)),
                    self.width/2
                ))
            )
            hub = hub.union(positioned_roller)
        
        return hub

omni = OmniWheel()
cq.exporters.export(omni.create_hub(), "advanced_04_omni_hub.step")
cq.exporters.export(omni.create_roller(), "advanced_04_omni_roller.step")
cq.exporters.export(omni.assemble(), "advanced_04_omni_complete.step")
print("✓ Omnidirectional wheel created")

# Example 5: Parametric Spring
print("Creating parametric spring...")

def create_spring(wire_diameter=2, coil_diameter=20, pitch=5, coils=10):
    """Create a parametric spring"""
    # Create helix path
    helix_height = pitch * coils
    
    # Generate points for the helix
    points = []
    segments = int(coils * 20)  # 20 points per coil
    
    for i in range(segments + 1):
        angle = (i / 20) * 2 * math.pi
        z = (i / segments) * helix_height
        x = (coil_diameter / 2) * math.cos(angle)
        y = (coil_diameter / 2) * math.sin(angle)
        points.append((x, y, z))
    
    # Create wire profile
    wire_profile = cq.Workplane("XY").circle(wire_diameter / 2)
    
    # Create path workplane and add points
    path = cq.Workplane("XY")
    for i, (x, y, z) in enumerate(points):
        if i == 0:
            path = path.moveTo(x, y)
        else:
            # Use spline to connect points smoothly
            prev_x, prev_y, prev_z = points[i-1]
            path = path.lineTo(x, y)
    
    # Create the spring using sweep
    # Note: This is simplified - true 3D helix sweep requires more complex approach
    spring = (
        cq.Workplane("XY")
        .circle(coil_diameter/2)
        .twistExtrude(helix_height, coils * 360)
        .faces(">Z or <Z")
        .shell(wire_diameter)
    )
    
    return spring

spring = create_spring(wire_diameter=1.5, coil_diameter=15, pitch=4, coils=8)
cq.exporters.export(spring, "advanced_05_spring.step")
print("✓ Parametric spring created")

# Example 6: Compliant Mechanism - Flexible Joint
print("Creating compliant flexure joint...")

flexure = (
    cq.Workplane("XY")
    .rect(40, 20)
    .extrude(10)
)

# Create flexure cuts
for i in range(3):
    y_offset = -6 + i * 6
    flexure = (
        flexure.faces(">Z")
        .workplane()
        .center(-15, y_offset)
        .rect(20, 1)
        .cutThruAll()
        .center(30, 0)
        .rect(20, 1)
        .cutThruAll()
    )

# Add mounting holes
flexure = (
    flexure.faces(">Z")
    .workplane()
    .pushPoints([(-18, 0), (18, 0)])
    .hole(4)
)

cq.exporters.export(flexure, "advanced_06_flexure_joint.step")
print("✓ Flexure joint created")

print("\n✅ All advanced examples created successfully!")
print("\nAdvanced techniques demonstrated:")
print("- Lofting between profiles")
print("- Sweeping along paths")
print("- Spline curves")
print("- Complex assemblies")
print("- Parametric mechanisms")
print("- Compliant mechanisms")
