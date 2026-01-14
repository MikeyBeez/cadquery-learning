#!/usr/bin/env python3
"""
Dolly Robot Assembly - Enhanced with Labels
This version adds text labels and dimensions to the exports
"""

import cadquery as cq
import os

class DollyRobotAssembly:
    """Complete Dolly robot assembly visualization with labels"""
    
    def __init__(self):
        # Overall dimensions
        self.total_height = 610  # 24 inches
        self.base_width = 300
        self.base_depth = 250
        
        # Component positions (from bottom)
        self.wheel_height = 35
        self.base_plate_height = 40
        self.power_station_bottom = 80
        self.mac_mini_bottom = 250
        self.torso_top = 400
        self.shoulder_height = 420
        self.head_bottom = 480
        
    def create_simplified_base(self):
        """Simplified base with wheels"""
        # Base plate
        base = (
            cq.Workplane("XY")
            .box(self.base_width, self.base_depth, 5)
            .translate((0, 0, self.base_plate_height))
        )
        
        # Add text label
        base = base.faces(">Z").workplane().text("BASE PLATE", 20, 2)
        
        # Drive wheels (simplified as cylinders)
        wheel_diameter = 70
        wheel_width = 25
        wheel_spacing = 200
        
        for x in [-wheel_spacing/2, wheel_spacing/2]:
            wheel = (
                cq.Workplane("YZ")
                .circle(wheel_diameter/2)
                .extrude(wheel_width)
                .translate((x, 0, self.wheel_height))
            )
            base = base.union(wheel)
        
        # Casters (simplified)
        caster_positions = [(80, 80), (-80, 80), (80, -80), (-80, -80)]
        for x, y in caster_positions:
            caster = (
                cq.Workplane("XY")
                .circle(15)
                .extrude(30)
                .translate((x, y, 10))
            )
            base = base.union(caster)
            
        return base
    
    def create_frame_structure(self):
        """Aluminum extrusion frame (simplified)"""
        extrusion_size = 20
        
        # Vertical posts
        posts = []
        post_positions = [
            (self.base_width/2 - 30, self.base_depth/2 - 30),
            (-self.base_width/2 + 30, self.base_depth/2 - 30),
            (self.base_width/2 - 30, -self.base_depth/2 + 30),
            (-self.base_width/2 + 30, -self.base_depth/2 + 30)
        ]
        
        frame = None
        for x, y in post_positions:
            post = (
                cq.Workplane("XY")
                .box(extrusion_size, extrusion_size, self.torso_top)
                .translate((x, y, self.torso_top/2 + self.base_plate_height))
            )
            frame = post if frame is None else frame.union(post)
            
        return frame
    
    def create_torso_components(self):
        """Simplified torso with Mac Mini and power station"""
        torso = cq.Workplane("XY")
        
        # Power station (simplified box)
        power_station = (
            cq.Workplane("XY")
            .box(180, 120, 130)
            .translate((0, 0, self.power_station_bottom + 65))
            .edges("|Z").fillet(10)
        )
        # Add label
        power_station = power_station.faces(">Y").workplane().text("POWER", 15, 2)
        torso = torso.union(power_station)
        
        # Mac Mini (simplified box)
        mac_mini = (
            cq.Workplane("XY")
            .box(197, 197, 36)
            .translate((0, 0, self.mac_mini_bottom + 18))
            .edges("|Z").fillet(5)
        )
        # Add label
        mac_mini = mac_mini.faces(">Y").workplane().text("MAC MINI", 15, 2)
        torso = torso.union(mac_mini)
        
        # Belly door location (simplified)
        door_indicator = (
            cq.Workplane("XZ")
            .rect(120, 80)
            .extrude(3)
            .translate((0, -self.base_depth/2, 
                       (self.power_station_bottom + self.mac_mini_bottom)/2))
        )
        # Add label
        door_indicator = door_indicator.faces(">Y").workplane().text("USB DOOR", 10, 1)
        torso = torso.union(door_indicator)
        
        return torso
    
    def create_arms(self):
        """Simplified robot arms"""
        # Shoulder joint
        shoulder_width = 60
        shoulder_offset = 100
        
        arms = None
        for side in [-1, 1]:  # Left and right arms
            # Upper arm
            upper_arm = (
                cq.Workplane("XY")
                .box(30, 30, 150)
                .translate((side * shoulder_offset, 0, 
                           self.shoulder_height - 75))
                .rotate((0, 0, 0), (1, 0, 0), side * 30)
            )
            
            # Lower arm  
            lower_arm = (
                cq.Workplane("XY")
                .box(25, 25, 120)
                .translate((side * (shoulder_offset + 40), 0,
                           self.shoulder_height - 180))
                .rotate((0, 0, 0), (1, 0, 0), side * 45)
            )
            
            # Gripper (simplified)
            gripper = (
                cq.Workplane("XY")
                .box(40, 15, 60)
                .translate((side * (shoulder_offset + 60), 0,
                           self.shoulder_height - 280))
            )
            
            arm_assembly = upper_arm.union(lower_arm).union(gripper)
            arms = arm_assembly if arms is None else arms.union(arm_assembly)
            
        return arms
    
    def create_head(self):
        """Simplified head with camera indicators"""
        # Head base
        head = (
            cq.Workplane("XY")
            .box(120, 100, 80)
            .translate((0, 0, self.head_bottom + 40))
            .edges("|Z").fillet(15)
        )
        
        # Add label
        head = head.faces(">Y").workplane().text("HEAD", 12, 2)
        
        # Camera indicators (simplified as cylinders)
        # Main camera
        camera1 = (
            cq.Workplane("XZ")
            .circle(20)
            .extrude(10)
            .translate((0, -50, self.head_bottom + 60))
        )
        head = head.union(camera1)
        
        # Detail camera
        camera2 = (
            cq.Workplane("XZ")
            .circle(15)
            .extrude(8)
            .translate((0, -50, self.head_bottom + 30))
        )
        head = head.union(camera2)
        
        # Status display area
        display = (
            cq.Workplane("XZ")
            .rect(80, 40)
            .extrude(2)
            .translate((0, -50, self.head_bottom + 40))
        )
        head = head.cut(display)
        
        return head
    
    def assemble_robot(self):
        """Combine all components into complete robot"""
        # Start with base
        robot = self.create_simplified_base()
        
        # Add frame
        frame = self.create_frame_structure()
        robot = robot.union(frame)
        
        # Add torso components
        torso = self.create_torso_components()
        robot = robot.union(torso)
        
        # Add arms
        arms = self.create_arms()
        robot = robot.union(arms)
        
        # Add head
        head = self.create_head()
        robot = robot.union(head)
        
        return robot

def create_svg_with_labels(obj, filename, view_direction, title):
    """Export SVG with title and labels"""
    # Create directories
    os.makedirs('hardware/svg', exist_ok=True)
    
    # Export the object as SVG
    cq.exporters.export(
        obj,
        f"hardware/svg/{filename}",
        opt={
            "projectionDir": view_direction,
            "width": 1200,
            "height": 900,
            "marginLeft": 100,
            "marginTop": 150,  # Extra space for title
            "showAxes": False,
            "showHidden": False,
            "strokeWidth": 0.5
        }
    )
    
    # Read the SVG and add title
    with open(f"hardware/svg/{filename}", 'r') as f:
        svg_content = f.read()
    
    # Find the closing </svg> tag and insert title before it
    title_text = f'''
    <!-- Title and labels -->
    <text x="600" y="50" text-anchor="middle" font-family="Arial, sans-serif" font-size="36" font-weight="bold" fill="black">{title}</text>
    <text x="600" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" fill="gray">Dolly Robot - Open Source Modular Robot</text>
    <text x="600" y="850" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="gray">Height: 610mm (24") | Width: 300mm | Depth: 250mm | Generated with CADQuery</text>
    
    <!-- Component labels -->
    <g font-family="Arial, sans-serif" font-size="14" fill="blue">
        <text x="200" y="200">HEAD UNIT</text>
        <text x="200" y="300">MAC MINI</text>
        <text x="200" y="400">POWER STATION</text>
        <text x="200" y="500">DRIVE MOTORS</text>
        <text x="200" y="600">BASE PLATE</text>
        
        <text x="900" y="300">CAMERA ARRAY</text>
        <text x="900" y="400">USB ACCESS</text>
        <text x="900" y="500">ARMS (2X)</text>
        <text x="900" y="600">WHEELS (2X)</text>
    </g>
'''
    
    # Insert before closing tag
    svg_content = svg_content.replace('</svg>', title_text + '\n</svg>')
    
    # Write back
    with open(f"hardware/svg/{filename}", 'w') as f:
        f.write(svg_content)

# Generate all parts
if __name__ == "__main__":
    dolly = DollyRobotAssembly()
    complete_robot = dolly.assemble_robot()
    
    # Create directories
    import os
    for dir in ['hardware/step', 'hardware/stl', 'hardware/svg']:
        os.makedirs(dir, exist_ok=True)
    
    # Export in multiple formats
    print("Generating Dolly robot complete assembly with labels...")
    
    # STEP for CAD
    cq.exporters.export(complete_robot, "hardware/step/dolly_complete_assembly.step")
    print("  ✓ STEP file (CAD exchange)")
    
    # STL for 3D printing
    cq.exporters.export(complete_robot, "hardware/stl/dolly_complete_assembly.stl")
    print("  ✓ STL file (3D printing)")
    
    # SVG views with labels
    views = [
        ('iso', (1, 1, 1), 'ISOMETRIC VIEW'),
        ('top', (0, 0, 1), 'TOP VIEW'),
        ('front', (1, 0, 0), 'FRONT VIEW'),
        ('side', (0, 1, 0), 'SIDE VIEW')
    ]
    
    for view_name, direction, title in views:
        filename = f"dolly_assembly_{view_name}_labeled.svg"
        create_svg_with_labels(complete_robot, filename, direction, title)
        print(f"  ✓ SVG {view_name} view with labels")
    
    print("\nAll files generated with proper labels!")
    print("\nThe SVG files now include:")
    print("  - View titles")
    print("  - Component labels")
    print("  - Dimensions")
    print("  - Project information")
