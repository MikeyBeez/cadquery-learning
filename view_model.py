#!/usr/bin/env python3
"""
View CadQuery models interactively
"""

import cadquery as cq
from OCP.Display import SimpleGui

# Load the gripper assembly code
from gripper_03_robot_gripper import RobotGripper

# Create gripper
gripper = RobotGripper()
assembly = gripper.assemble()

# Display in viewer
viewer = SimpleGui()
viewer.display(assembly)
viewer.start()
