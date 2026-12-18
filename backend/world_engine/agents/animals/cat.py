from world_engine.agents.animal import Animal
from world_engine.attributes.needs_attr import NeedsAttr
from world_engine.constants import (
    CAT_ENERGY_GAIN_PER_SLEEP_STEP,
    CAT_SLEEP_TRIGGER,
    CAT_SLEEP_UNTIL,
    MAX_CAT_ENERGY,
)
from world_engine.step_update.cat_step_update import CatStepUpdate
from world_engine.trees.cat_tree import create_cat_tree


class Cat(Animal):
    def __init__(self, model, **kwargs):
        super().__init__(model, "Cat", **kwargs)
        self.needs = NeedsAttr(energy=MAX_CAT_ENERGY)
        self.behavior_tree = create_cat_tree(
            self, CAT_SLEEP_TRIGGER, CAT_ENERGY_GAIN_PER_SLEEP_STEP, CAT_SLEEP_UNTIL
        )

    def step(self):
        super().step(step_update=CatStepUpdate())
