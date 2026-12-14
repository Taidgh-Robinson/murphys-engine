from world_engine.actions.action import Action


class Rest(Action):
    def __init__(self, energy_gain = 30):
        self.energy_gain = energy_gain

    def can_execute(self, agent):
        return agent.needs.energy < 100

    def execute(self, agent):
        agent.needs.energy = min(
            100,
            agent.needs.energy + self.energy_gain
        )