#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloWorldTalker(Node):
    def __init__(self):
        super().__init__("hello_world_talker")
        self.counter = 0
        self.hello_world_publisher = self.create_publisher(
            String,
            "hello_world",
            10
        )
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = f"Hello World: {str(self.counter)}"
        self.hello_world_publisher.publish(msg)
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = HelloWorldTalker()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == ' __main__':
    main()