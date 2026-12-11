from world_engine.agents.base_agent import BaseAgent


class Human(BaseAgent):
    def __init__(self, model, age, **kwargs):
        super().__init__(model, **kwargs)
        self.age = age

    def step(self):
        print(
            str(self)
        )
        self.age += 1

    def __str__(self):
        return f"[{self.base_attributes.id}] name: {self.base_attributes.name} age: {self.age}"