import asyncio
import roslibpy
import base64
import cv2
import numpy as np
import struct
import io
import binascii, hashlib


from datetime import datetime, timezone

# todo consider a better name. one that makes it clear we're sending data from ros to osh
class VideoPublisher:

    def __init__(self, client, datastream):
        self.datastream = datastream.get()
        self.topic = roslibpy.Topic(client, "/usb_cam/image_raw/compressed", "sensor_msgs/CompressedImage")


    def encode_swe_video_frame(self, timestamp, jpeg_bytes):
        # print("jpeg_bytes length: " + str(len(jpeg_bytes)))
        # print(timestamp)
        # print(jpeg_bytes)

        return (
            struct.pack(">d", timestamp) +
            # struct.pack(">i", 0) +
            # struct.pack(">i", len(jpeg_bytes)) +   
            jpeg_bytes                            
        )


    def _callback(self, msg):
        print("video publisher callback...")
        
        dt = datetime.now(timezone.utc)
        jpeg_bytes = base64.b64decode(msg["data"])
        payload = self.encode_swe_video_frame(dt.timestamp(), jpeg_bytes)
        self.datastream.insert_bytes(payload)


    def start(self):
        self.topic.subscribe(self._callback)


    def stop(self):
        self.topic.unsubscribe()

