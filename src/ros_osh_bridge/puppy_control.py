import time
import json

from oshconnect import(
    DataRecordSchema,
    VectorSchema,
    QuantitySchema,
    ControlStream,
    StreamableModes,
    UCUMCode
)

class PuppyControl:


    def __init__(self, oshconnect, publisher):
        self.oshconnect = oshconnect
        self.controlstream = None
        self.publisher = publisher
        self.schema = DataRecordSchema(
            label="Puppy Pi Control",
            name="puppy pi control",
            description="Puppy pi control",
            definition="http://sensorml.com/ont/swe/property/controls", # not sure what this should be. this url doesn't exist but it's what nic used in yahboom
            updatable=True,
            fields=[
                VectorSchema(
                    label="Velocity",
                    name="velocity",
                    definition="http://sensorml.com/ont/swe/property/PlatformVelocity",
                    reference_frame="http://www.opengis.net/def/cs/OGC/0/ENU",
                    coordinates=[
                        QuantitySchema(
                            label="X Velocity",
                            name="vx",
                            definition="http://qudt.org/vocab/quantitykind/LinearVelocity",
                            uom=UCUMCode(code="m/s"),
                            axis_id="X"
                        ),
                        QuantitySchema(
                            label="Y Velocity",
                            name="vy",
                            definition="http://qudt.org/vocab/quantitykind/LinearVelocity",
                            uom=UCUMCode(code="m/s"),
                            axis_id="Y"
                        ),
                        QuantitySchema(
                            label="Z Velocity",
                            name="viz",
                            definition="http://qudt.org/vocab/quantitykind/LinearVelocity",
                            uom=UCUMCode(code="m/s"),
                            axis_id="Z"
                        )
                    ]
                )
            ]
        )


    def set_control_stream(self, controlstream):
        self.controlstream = controlstream


    def add_control_stream(self):
        existing_control_streams = self.oshconnect.get_system().discover_controlstreams()

        # for control_stream in existing_control_streams:
            # if control_stream.name == self.schema.label:
                # self.control_stream = ControlStream(node=self.oshconnect.get_node(), controlstream_resource=control_stream)
                # print("existing puppy control stream found; skipping creation")
                # return

        print("creating puppy control stream")
        self.control_stream = self.oshconnect.get_system().add_and_insert_control_stream(self.schema)


    async def init_control_stream(self):
        self.controlstream.set_connection_mode(StreamableModes.BIDIRECTIONAL)
        self.controlstream.initialize()


    def get_control_stream(self):
        return self.control_stream


    def get_command_params(self, forward):
        params = {
            "params": {
                "forward": forward
            }
        }

        return json.dumps(params)


    def send_forward_command_for_duration(self, duration):
        count = 0
        while count < duration:
            self.control_stream.publish_command(self.get_command_params(True))
            count += 1
            time.sleep(1)
        
        self.control_stream.publish_command(self.get_command_params(False))


    def subscribe_callback(self, mqtt_client, user_data, message):
        self.publisher.publish()


    def subscribe(self):
        self.controlstream.subscribe(callback=self.subscribe_callback)    
