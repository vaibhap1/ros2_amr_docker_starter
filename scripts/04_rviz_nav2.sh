#!/usr/bin/env bash
set -euo pipefail
source /opt/ros/humble/setup.bash
source /root/ros2_ws/install/setup.bash || true
export TURTLEBOT3_MODEL=burger
# Start Nav2 bringup with a sample map (you can create your own via SLAM)
ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False