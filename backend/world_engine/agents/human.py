from world_engine.agents.base_agent import BaseAgent
from world_engine.attributes.needs_attr import NeedsAttr
from world_engine.constants import MAX_HUMAN_ENERGY
from world_engine.decisions.human_tree import create_human_tree
from world_engine.step_update.human_step_update import HumanStepUpdate


class Human(BaseAgent):
    def __init__(self, model, age, **kwargs):
        super().__init__(model, **kwargs)
        self.age = age
        self.needs = NeedsAttr(energy=MAX_HUMAN_ENERGY)
        self.behavior_tree = create_human_tree(self)

    def step(self):
        super().step(step_update=HumanStepUpdate())

    def __str__(self):
        return f"[{self.base_attributes.id}] name: {self.base_attributes.name} age: {self.age}"
