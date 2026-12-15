from world_engine.actions.action import Action
from world_engine.attributes.status_attr import Statuses


class Rest(Action):
    def __init__(self, energy_gain=13):
        self.energy_gain = energy_gain

    def can_execute(self, agent):
        return agent.needs.energy < 100

    def execute(self, agent):
        agent.status.status = Statuses.SLEEPING
        agent.needs.energy = min(100, agent.needs.energy + self.energy_gain)
