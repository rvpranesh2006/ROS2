# robot_nav/nav_publisher.py

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
import time

class NavPublisher(Node):
    def __init__(self):
        super().__init__('nav_publisher')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('Navigation publisher started')
        self.timer = self.create_timer(1.0, self.move_robot)
        self.step = 0

    def move_robot(self):
        twist = Twist()
        # Move in a square pattern
        if self.step % 4 == 0:
            self.get_logger().info('Moving forward...')
            twist.linear.x = 0.2
            twist.angular.z = 0.0
        elif self.step % 4 == 1:
            self.get_logger().info('Turning 90 degrees...')
            twist.linear.x = 0.0
            twist.angular.z = math.pi / 4
        elif self.step % 4 == 2:
            self.get_logger().info('Moving forward...')
            twist.linear.x = 0.2
            twist.angular.z = 0.0
        elif self.step % 4 == 3:
            self.get_logger().info('Stopping...')
            twist.linear.x = 0.0
            twist.angular.z = 0.0
        self.publisher_.publish(twist)
        self.step += 1

def main(args=None):
    rclpy.init(args=args)
    node = NavPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
