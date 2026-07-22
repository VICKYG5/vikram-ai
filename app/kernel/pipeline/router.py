"""
Pipeline Router
"""


class PipelineRouter:

    def route(
        self,
        task,
    ):
        capability = task.metadata.get(
            "capability",
            "chat",
        )

        if capability == "browser":
            return [
                "browser",
                "chat",
            ]

        if capability == "coding":
            return [
                "coding",
                "chat",
            ]

        if capability == "terminal":
            return [
                "terminal",
                "chat",
            ]

        return [
            "chat",
        ]


router = PipelineRouter()
