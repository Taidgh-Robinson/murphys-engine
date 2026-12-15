from abc import ABC, abstractmethod


class StepUpdate(ABC):
    @abstractmethod
    def execute(self, agent):
        pass
