import os
import sys

# todo use python 3.12 and install oshconnect via pip install -e .
# current_dir = os.path.dirname(__file__)
# oshconnect_path = os.path.join(current_dir, "oshconnect_python", "src")
# sys.path.append(os.path.abspath(oshconnect_path))

from oshconnect import(
    OSHConnect,
    Node,
    StreamableModes,
    Datastream,
    ControlStream
)

# todo should def refactor this
class OSHConnectInit:
    def __init__(self, name):
        self.oshconnect = OSHConnect(name)
        self.node = None
        self.system = None
        self.datastreams = None


    def get_node(self):
        if not self.node:
            print("Node has not been initialized")

        return self.node


    def get_system(self):
        if not self.system:
            print("System has not been initialized")

        return self.system


    def get_datastreams(self):
        return self.datastreams


    async def init_node(self, address, port):
        self.node = Node("http", address, port, "admin", "admin", enable_mqtt=True)
        self.oshconnect.add_node(self.node)
        self.oshconnect.discover_systems()
        self.oshconnect.discover_datastreams()
        self.oshconnect.discover_controlstreams()

        self.system = self.oshconnect.find_system("urn:osh:sensor:puppypi")
        self.datastreams = self.oshconnect.get_datastreams()

    
    def get_puppy_controlstream(self):
        controlstreams = self.oshconnect.get_controlstreams()

        for controlstream in controlstreams:
            if controlstream.get_underlying_resource().input_name == "MovementControl":
                return controlstream

        return None


    # todo remove
    # async def start_datastreams(self):
        # datastreamResources = self.system.discover_datastreams()

        # all datastreams are set to PUSH mode
        # for datastreamResource in datastreamResources:
            # datastream = Datastream(datastreamResource.ds_id, self.node, datastreamResource)
            # datastream.set_connection_mode(StreamableModes.PUSH)
            # datastream.initialize()
            # datastream.start()



