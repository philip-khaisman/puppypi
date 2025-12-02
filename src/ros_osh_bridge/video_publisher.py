import asyncio
import roslibpy
import cv2
import numpy

from datetime import datetime, timezone

# todo consider a better name. ones that makes it clear we're sending data from ros to osh
class VideoPublisher:


    def __init__(self, client, datastream):
        self.datastream = datastream
        self.topic = roslibpy.Topic(client, "/usb_cam/image_raw", "sensor_msgs/msg/Image")


    def _callback(self, msg):
        rgb = self.yuy2_to_rgb(msg)
        img = self.generate_osh_image(rgb)

        # todo can i get a timestamp from the pi?
        # timestamp = datetime.now(timezone.utc).isoformat()

        # print("inserting to datastream: ", self.datastream.get_id())

        # self.datastream.insert(data)


    def subscribe( self):
        self.topic.subscribe(self._callback)


    def unsubscribe(self):
        self.topic.unsubscribe()


    def yuy2_to_rgb(self, msg):
        yuy2 = np.frombuffer(msg.data, dtype=np.uint8).reshape((msg.height, msg.width, 2))
        
        return cv2.cvtColor(yuy2, cv2.COLOR_YUV2RGB_YUY2)


    def generate_osh_img(self, rgb):
        osh_img = []
        
        for y in range(rgb.shape[0]):
            row = []
            
            for x in range(rgb.shape[1]):
                pixel = {
                    "Red": int(rgb[y, x, 0]),
                    "Green": int(rgb[y, x, 1]),
                    "Blue": int(rgb[y, x, 2])
                }

                row.append(pixel)

            osh_img.append(row)

        return osh_img


