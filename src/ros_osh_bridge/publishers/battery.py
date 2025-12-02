import asyncio
import roslibpy

from datetime import datetime, timezone

# todo consider a better name. ones that makes it clear we're sending data from ros to osh
class BatteryPublisher:
    

    def __init__(self, client, datastream):
        self.datastream = datastream.get()
        self.topic = roslibpy.Topic(client, "/ros_robot_controller/ros_robot_controller/battery", "std_msgs/UInt16")


    def _callback(self, msg):
        timestamp = datetime.now(timezone.utc).isoformat()
        
        data = {
            "resultTime": timestamp,
            "phenomenonTime": timestamp,
            "result": {
                "Voltage": msg["data"]
            }
        }

        print("inserting to datastream: ", str(self.datastream))

        self.datastream.insert(data)


    def start(self):
        self.topic.subscribe(self._callback)

    
    def stop(self):
        self.topic.unsubscribe()
