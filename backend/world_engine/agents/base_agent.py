from mesa import Agent

from world_engine.actions.action import Action
from world_engine.attributes.base_agent_atr import BaseAgentAtr
from world_engine.attributes.status_attr import Status
from world_engine.attributes.travel_attr import TravelAttr
from world_engine.config.logger import logger


class BaseAgent(Agent):
    def __init__(self, model, name):
        super().__init__(model)
        self.base_attributes = BaseAgentAtr(name=name)
        self.status: Status = Status()
        self.travel_attr: TravelAttr = TravelAttr()

    def step(self, step_update=None, choose=None):
        logger.info(
            f"[{self.base_attributes.id}] - {self.base_attributes.name} needs to pick an action"
        )
        if step_update:
            step_update.execute(self)

        action = None

        if choose:
            action: Action = choose(self)
        if action and action.can_execute(agent=self):
            action.execute(self)
