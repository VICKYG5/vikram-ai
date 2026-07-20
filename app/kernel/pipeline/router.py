class PipelineRouter:

    def route(self, task):

        capability = task.metadata.get("capability")

        if capability:
            return capability

        return "chat"


router = PipelineRouter()
