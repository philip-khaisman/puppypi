import asyncio
import roslibpy

from datetime import datetime, timezone

# todo consider a better name. ones that makes it clear we're sending data from ros to osh
class PositionPublisher:
    

    def __init__(self, client, datastream):
        self.datastream = datastream.get()
        self.topic = roslibpy.Topic(client, "/nmea_navsat_driver/fix", "sensor_msgs/msg/NavSatFix")


    def _callback(self, msg):
        timestamp = datetime.now(timezone.utc).isoformat()

        print("position data:")
        print(msg)
        
        data = {
            "resultTime": timestamp,
            "phenomenonTime": timestamp,
            "result": {
                "Position": {
                    "lat": msg["latitude"],
                    "lon": msg["longitude"],
                    "alt": msg["altitude"]
                }

            }
        }

        self.datastream.insert(data)


    def start(self):
        self.topic.subscribe(self._callback)

    
    def stop(self):
        self.topic.unsubscribe()


