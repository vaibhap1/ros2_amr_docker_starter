import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose

class Nav2GoalClient(Node):
    def __init__(self):
        super().__init__('nav2_goal_client')
        self._ac = ActionClient(self, NavigateToPose, 'navigate_to_pose')

    def send_goal(self, x, y, yaw=0.0, frame='map'):
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = PoseStamped()
        goal_msg.pose.header.frame_id = frame
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        # Simple yaw to quaternion (Z-only)
        import math
        qz = math.sin(yaw/2.0)
        qw = math.cos(yaw/2.0)
        goal_msg.pose.pose.orientation.z = qz
        goal_msg.pose.pose.orientation.w = qw

        self._ac.wait_for_server()
        self.get_logger().info(f'Sending goal to ({x:.2f}, {y:.2f}, yaw={yaw:.2f})')
        send_future = self._ac.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self, send_future)
        goal_handle = send_future.result()
        if not goal_handle.accepted:
            self.get_logger().warn('Goal rejected.')
            return
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        result = result_future.result().result
        self.get_logger().info(f'Goal result: {result}')

def main():
    rclpy.init()
    node = Nav2GoalClient()
    try:
        # Example goal (adjust based on your map)
        node.send_goal(1.0, 0.0, 0.0)
    finally:
        node.destroy_node()
        rclpy.shutdown()