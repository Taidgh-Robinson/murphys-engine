from world_engine.agents.animal import Animal


class Dog(Animal):
    def __init__(self, model, **kwargs):
        super().__init__(model, "Dog", **kwargs)

    def step(self, step_update=None, choose=None):
        super().step(step_update=step_update, choose=choose)
