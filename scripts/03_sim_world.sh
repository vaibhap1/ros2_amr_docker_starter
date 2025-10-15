#!/usr/bin/env bash
set -euo pipefail
source /opt/ros/humble/setup.bash
source /root/ros2_ws/install/setup.bash || true
export TURTLEBOT3_MODEL=burger
# Launch Gazebo with TurtleBot3 empty world
ros2 launch turtlebot3_gazebo empty_world.launch.py