# !/usr/bin/env python3
import rclpy
from rclpy.node import Node
from oshconnect.osh_connect_datamodels import Node as OSHNode

class OSHPuppyBridge(Node):
    def __init__(self):
        super.__init__("osh_puppy_bridge")
        self.get_logger().info("Starting osh_puppy_bridge node")

def main(args=None):
    rclpy.init(args=args)
    rclpy.shutdown()

if __name__ == "__main__":
    main()