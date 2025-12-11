import asyncio
import time
import json
import roslibpy

from osh_init import OSHConnectInit
from datastreams.battery import BatteryDatastream
from datastreams.video import VideoDatastream
from datastreams.velocity import VelocityDatastream
from datastreams.position import PositionDatastream
from publishers.battery import BatteryPublisher
from publishers.video import VideoPublisher
from publishers.position import PositionPublisher
from subscribers.velocity import VelocitySubscriber
from puppy_control import PuppyControl
from puppy_control_publisher import PuppyControlPublisher

from oshconnect import(
    ControlStream,
    ControlStreamResource,
    TimeInstant, 
    TimePeriod, 
    TimeUtils,
    APIResourceTypes,
    DataRecordSchema,
    BooleanSchema
)


def main():
    # initiate ros connection
    ros_client = ros_init()

    # initiate osh connection
    osh_connect = OSHConnectInit("ros_osh_bridge")

    # initiate osh node
    asyncio.run(osh_connect.init_node("192.168.8.136", "8282"))

    # initiate osh system
    system_opts = {
        "name": "puppypi",
        "label": "puppypi",
        "urn": "urn:puppypi:001"
    }

    # find puppy pi driver
    puppypi_system = osh_connect.get_system()
    if not puppypi_system:
        print("Puppy pi system not found")
        return

    # datastreams
    battery_datastream = BatteryDatastream(osh_connect)
    video_datastream = VideoDatastream(osh_connect)
    velocity_datastream = VelocityDatastream(osh_connect)
    position_datastream = PositionDatastream(osh_connect)

    # todo don't need any of this. reading velocity from process output
    # initiate control streams
    # puppy_control_publisher = PuppyControlPublisher(ros_client)
    # puppy_control = PuppyControl(osh_connect, puppy_control_publisher)
    # control_stream = osh_connect.get_puppy_controlstream()
    # control_stream.init_mqtt()
    # puppy_control.set_control_stream(control_stream)
    # puppy_control.subscribe()

    # start ros listeners
    # battery_publisher = BatteryPublisher(ros_client, battery_datastream)
    # battery_publisher.start()

    # video_publisher = VideoPublisher(ros_client, video_datastream)
    # video_publisher.start()

    position_publisher = PositionPublisher(ros_client, position_datastream)
    position_publisher.start()

    # velocity_subscriber = VelocitySubscriber(ros_client, velocity_datastream)
    # velocity_subscriber.start()

    try:
        while ros_client.is_connected:
            pass
    except KeyboardInterrupt:
        print("Shutting down...")

        if battery_publisher:
            battery_publisher.unsubscribe()

        ros_client.terminate()


def ros_init():
    client = roslibpy.Ros(host="localhost", port=9090)
    client.run()

    return client


if __name__ == "__main__":
    main()
