from abc import ABC, abstractmethod


class Action(ABC):
    @abstractmethod
    def can_execute(self, agent) -> bool:
        pass

    @abstractmethod
    def execute(self, agent):
        pass
