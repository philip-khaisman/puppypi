from oshconnect import(
    DataRecordSchema,
    TimeSchema,
    DataArraySchema,
    CountSchema,
    URI,
    StreamableModes,
    Datastream
)

class VideoDatastream:
    

    def __init__(self, oshconnect):
        self.datastreams = oshconnect.get_datastreams()
        self.datastream = None;
        self.set_datastream()


    def set_datastream(self):
        for datastream in self.datastreams:
            if datastream.get_resource().output_name == "Video":
                self.datastream = datastream
                self.datastream.init_mqtt()


    def get(self):
        return self.datastream


