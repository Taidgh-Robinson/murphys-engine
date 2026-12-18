from world_engine.agents.animal import Animal
from world_engine.attributes.needs_attr import NeedsAttr
from world_engine.decisions.cat_tree import create_cat_tree


class Cat(Animal):
    def __init__(self, model, **kwargs):
        super().__init__(model, "Cat", **kwargs)
        self.needs = NeedsAttr(energy=190)
        self.cat_tree = create_cat_tree(self)

    def step(self):
        self.needs.energy -= 6
        self.cat_tree.tick()
