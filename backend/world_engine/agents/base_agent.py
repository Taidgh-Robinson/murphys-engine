from mesa import Agent

from world_engine.attributes.base_agent_atr import BaseAgentAtr


class BaseAgent(Agent):
    def __init__(self, model, name):
        super().__init__(model)
        self.base_attributes = BaseAgentAtr(name=name)
