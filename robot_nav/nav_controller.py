# robot_nav/nav_controller.py

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

class NavController(Node):
    def __init__(self):
        super().__init__('nav_controller')
        self.subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10
        )
        self.get_logger().info('Navigation controller started')

    def odom_callback(self, msg):
        position = msg.pose.pose.position
        orientation = msg.pose.pose.orientation
        self.get_logger().info(
            f"Position → x: {position.x:.2f}, y: {position.y:.2f}"
        )

def main(args=None):
    rclpy.init(args=args)
    node = NavController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
