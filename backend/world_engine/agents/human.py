from world_engine.agents.base_agent import BaseAgent
from world_engine.attributes.needs_attr import NeedsAttr
from world_engine.decisions.human_decision import choose
from world_engine.actions.action import Action
from world_engine.config.logger import logger


class Human(BaseAgent):
    def __init__(self, model, age, **kwargs):
        super().__init__(model, **kwargs)
        self.age = age
        self.needs = NeedsAttr(energy=100)

    def step(self):
        #Going to want to define a step update function on all agents
        self.needs.energy -= 5
        logger.info(f"[{self.base_attributes.id}] - {self.base_attributes.name} needs to pick an action")
        action: Action = choose(self)
        if action and action.can_execute(agent=self):
            action.execute(self)


    def __str__(self):
        return f"[{self.base_attributes.id}] name: {self.base_attributes.name} age: {self.age}"