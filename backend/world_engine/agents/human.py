from world_engine.agents.base_agent import BaseAgent


class Human(BaseAgent):
    def __init__(self, model, age, **kwargs):
        super().__init__(model, **kwargs)
        self.age = age

    def step(self):
        print(
            f"My name is {self.base_attributes.name} I have a uuid of {self.base_attributes.id} and I am {self.age} years old"
        )
        self.age += 1
