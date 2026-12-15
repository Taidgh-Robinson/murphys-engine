from world_engine.actions.action import Action
from world_engine.attributes.status_attr import Statuses


class Walk(Action):
    def __init__(self, speed=1):
        self.speed = speed

    def can_execute(self, agent):
        return agent.travel_attr.distance > 0

    def execute(self, agent):
        agent.status.status = Statuses.WALKING
        agent.travel_attr.distance = max(0, agent.travel_attr.distance - self.speed)
