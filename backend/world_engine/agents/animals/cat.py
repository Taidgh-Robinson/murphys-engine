from world_engine.agents.animal import Animal


class Cat(Animal):
    def __init__(self, model, **kwargs):
        super().__init__(model, "Cat", **kwargs)
