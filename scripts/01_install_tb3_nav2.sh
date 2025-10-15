#!/usr/bin/env bash
set -euo pipefail
# Install TurtleBot3 simulation and Nav2 stack
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
  ros-humble-turtlebot3* \
  ros-humble-gazebo-ros-pkgs ros-humble-nav2-bringup ros-humble-slam-toolbox \
  git
# Environment for TurtleBot3 model
echo 'export TURTLEBOT3_MODEL=burger' >> /root/.bashrc