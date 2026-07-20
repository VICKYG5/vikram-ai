from abc import ABC,abstractmethod


class Router(ABC):

    @abstractmethod
    def route(self,task):
        ...
