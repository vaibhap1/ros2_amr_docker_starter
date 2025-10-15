#!/usr/bin/env bash
set -euo pipefail
cd /root/ros2_ws
source /opt/ros/humble/setup.bash
rosdep update
rosdep install --from-paths src --ignore-src -r -y || true
colcon build --symlink-install
echo "source /root/ros2_ws/install/setup.bash" >> ~/.bashrc