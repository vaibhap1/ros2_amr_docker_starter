import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
import time

class MoveSquare(Node):
    def __init__(self):
        super().__init__('move_square')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.rate = self.create_rate(10)
        self.side_time = 2.0  # seconds forward per side (adjust to match sim)
        self.turn_time = 1.6  # seconds turning ~90deg (adjust as needed)
        self.linear_speed = 0.2
        self.angular_speed = 1.0

    def move_forward(self, duration):
        msg = Twist()
        msg.linear.x = self.linear_speed
        end = time.time() + duration
        while rclpy.ok() and time.time() < end:
            self.pub.publish(msg)
            self.rate.sleep()
        self.stop()

    def turn_left(self, duration):
        msg = Twist()
        msg.angular.z = self.angular_speed
        end = time.time() + duration
        while rclpy.ok() and time.time() < end:
            self.pub.publish(msg)
            self.rate.sleep()
        self.stop()

    def stop(self):
        self.pub.publish(Twist())

def main():
    rclpy.init()
    node = MoveSquare()
    try:
        for _ in range(4):
            node.get_logger().info('Forward')
            node.move_forward(node.side_time)
            node.get_logger().info('Turn')
            node.turn_left(node.turn_time)
        node.stop()
    finally:
        node.destroy_node()
        rclpy.shutdown()