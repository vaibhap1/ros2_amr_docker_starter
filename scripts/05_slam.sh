#!/usr/bin/env bash
set -euo pipefail
source /opt/ros/humble/setup.bash
source /root/ros2_ws/install/setup.bash || true
export TURTLEBOT3_MODEL=burger
# Run SLAM toolbox in the simulation
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True