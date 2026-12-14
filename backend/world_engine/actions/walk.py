from world_engine.actions.action import Action


class Walk(Action):
    def __init__(self, speed=1, dist=2):
        self.speed = speed
        self.dist = dist

    def can_execute(self, agent):
        return agent.needs.energy < 100

    def execute(self, agent):
        agent.needs.energy = min(100, agent.needs.energy + self.energy_gain)
