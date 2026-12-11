from world_engine.agents.base_agent import BaseAgent


#This class doesnt do anything yet, its just going to act as a sorter for animals. When I add decisions it will handle the step though.
class Animal(BaseAgent):
    def __init__(self, model, type, **kwargs):
        super().__init__(model, **kwargs)
        self.type = type

    def step(self):
        print(
            str(self)
        )

    def __str__(self):
        return f"[{self.base_attributes.id}] name: {self.base_attributes.name} type: {self.type}"