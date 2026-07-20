from abc import ABC,abstractmethod


class Workflow(ABC):

    @abstractmethod
    async def run(self,task,context):
        ...
