class BatteryDatastream: 

    def __init__(self, osh_connect):
        self.datastreams = osh_connect.get_datastreams()
        self.datastream = None
        self.set_datastream()


    def set_datastream(self):
        for datastream in self.datastreams:
            if datastream.get_resource().output_name == "BatteryVoltage":
                self.datastream = datastream
                self.datastream.init_mqtt()


    def get(self):
        return self.datastream


