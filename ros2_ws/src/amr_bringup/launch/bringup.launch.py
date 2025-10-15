from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Placeholder bringup that might start your custom nodes
    return LaunchDescription([
        Node(package='amr_control', executable='move_square', output='screen'),
    ])