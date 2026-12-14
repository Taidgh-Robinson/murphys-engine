from world_engine.actions.action import Action
from world_engine.attributes.status_attr import Statuses


class Idle(Action):
    def __init__(self):
        pass

    def can_execute(self, agent):
        return True

    def execute(self, agent):
        agent.status.status = Statuses.IDLE
