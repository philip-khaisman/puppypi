import roslibpy
import json

class VelocitySubscriber:

    def __init__(self, ros_client, datastream):
        self.ros_client = ros_client
        self.datastream = datastream
        self.topic = roslibpy.Topic(ros_client, '/puppy_control/velocity/autogait', 'puppy_control_msgs/msg/Velocity')


    def start(self):
        self.datastream.get().subscribe(callback=self._callback)

    def _callback(self, _mqtt_client, _user_data, message):
        payload_str = message.payload.decode("utf-8")
        payload_dict = json.loads(payload_str)
        x = payload_dict["result"]["vx"]
        yaw_rate = payload_dict["result"]["vz"]

        if (x > -0.1 and x < 0.1) and (yaw_rate > -0.005 and yaw_rate < 0.005):
            x = 0.0
            yaw_rate = 0.0

        self.topic.publish(
            roslibpy.Message(
                {
                    "x": x,
                    "y": 0.0,
                    "yaw_rate": yaw_rate
                }
            )
        )

