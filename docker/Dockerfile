# Optional custom image: extend desktop for extra tools if needed
FROM osrf/ros:humble-desktop
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip python3-colcon-common-extensions \
    ros-humble-rqt ros-humble-rqt-graph ros-humble-ros2-control \    ros-humble-plotjuggler-ros \    && rm -rf /var/lib/apt/lists/*