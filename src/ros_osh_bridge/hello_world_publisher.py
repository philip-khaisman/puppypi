import roslibpy
import threading
import sys
import os
import asyncio

from datetime import datetime, timezone

# todo use python 3.12 and install oshconnect via pip install -e .
current_dir = os.path.dirname(__file__)
oshconnect_path = os.path.join(current_dir, "oshconnect_python", "src")
sys.path.append(os.path.abspath(oshconnect_path))

from oshconnect import(
    OSHConnect, 
    Node, 
    DataRecordSchema, 
    TimeSchema, 
    QuantitySchema, 
    URI, 
    UCUMCode,
    StreamableModes
)

osh = None
local_node = None
data_stream = None

async def connect():
    print('connecting to osh...')

    global osh
    global local_node

    osh = OSHConnect("ros_osh_bridge")
    local_node = Node("http", "192.168.8.136", 8080, "admin", "admin", enable_mqtt=True)
    osh.add_node(local_node)

async def insert(battery_data):
    print('inseting battery data...')

    datastream.insert(battery_data)

async def init_data_stream():
    datastream_schema = DataRecordSchema(
        label="PuppyPi Battery State",
        description="puppypi battery state",
        # not sure what this should be
        definition="http://sensorml.com/ont/swe/property/BatteryLevel",
        fields=[]
    )

    timestamp = TimeSchema(
        label="Timestamp",
        name="timestamp",
        description="Timestamp of the battery level",
        definition="http://www.opengis.net/def/property/OGC/0/SamplingTime",
        uom=URI(href="http://www.opengis.net/def/uom/ISO-8601/0/Gregorian")
    )

    battery_voltage = QuantitySchema(
        label="Voltage",
        name="voltage",
        definition="http://qudt.org/vocab/quantitykind/Voltage",
        description="Current reported battery pack voltage",
        uom=UCUMCode(code='V', label='Voltage')
    )

    datastream_schema.fields.append(timestamp)
    datastream_schema.fields.append(battery_voltage)

    # osh.add_datastream(datastream_schema, system)
    global datastream
    datastream = system.add_insert_datastream(datastream_schema)
    datastreams = system.discover_datastreams()

    datastream.set_connection_mode(StreamableModes.PUSH)
    datastream.initialize()
    datastream.start()



print('connecting to ros bridge...')

client = roslibpy.Ros(host='localhost', port=9090)
client.run()

asyncio.run(connect())

print('adding system to node...')

system_opts = {
    "name": "puppypi",
    "label": "puppypi",
    "urn": "urn:puppypi:001",
    "parent_node": local_node
}

# maybe i dont need to run this if the system already exists
system = osh.create_and_insert_system(system_opts, local_node)
local_node.discover_systems()

asyncio.run(init_data_stream())

def battery_callback(msg):
    timestamp = datetime.now(timezone.utc).isoformat()    
    battery_data = {
        "resultTime": timestamp,
        "phenomenonTime": timestamp,
        "result": {
            "voltage": msg["data"]
        }
    }

    print('inserting to datastream: ', datastream.get_id())
    
    asyncio.run(insert(battery_data))

# talker = roslibpy.Topic(client, '/hello_world', 'std_msgs/String')

battery_topic = roslibpy.Topic(client, '/ros_robot_controller/ros_robot_controller/battery', 'std_msgs/UInt16')
battery_topic.subscribe(battery_callback)

try:
    while client.is_connected:
        pass
except KeyboardInterrupt:
    print('Shutting down...')
    battery_topic.unsubscribe()
    client.terminate()

# def publish(): 
#     threading.Timer(1.0, publish).start()
#     talker.publish(roslibpy.Message({'data': 'hello from python 3.11'}))
    
# print('publishing message...')

# publish() 
