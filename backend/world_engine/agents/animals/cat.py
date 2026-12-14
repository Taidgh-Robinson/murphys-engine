from world_engine.agents.animal import Animal


class Cat(Animal):
    def __init__(self, model, **kwargs):
        super().__init__(model, "Cat", **kwargs)

    def step(self, step_update=None, choose=None):
        super().step(step_update=step_update, choose=choose)
