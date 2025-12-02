# !/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import UInt16

class BatteryListener(Node):
    def __init__(self):
        super().__init__("battery_listener")
        self.battery_listener = self.create_subscription(
            UInt16,
            "ros_robot_controller/ros_robot_controller/battery",
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        self.get_logger().info(str(msg.data))

def main(args=None):    
    rclpy.init(args=args)
    node = BatteryListener()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == ' __main__':
    main()