import asyncio
import roslibpy

class PuppyControlPublisher:


    def __init__(self, client):
        self.topic = roslibpy.Topic(client, '/puppy_control/velocity/autogait', 'puppy_control_msgs/msg/Velocity')


    def publish(self):
        print("*** PUBLISHING TO /puppy_control/velocity/autogait topic")

        # self.topic.publish(roslibpy.Message({
            # "x": 16.0,
            # "y": 0.0,
            # "yaw_rate": 0.0

        # }))


