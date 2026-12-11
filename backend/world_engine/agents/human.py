from mesa import Agent


class Human(Agent):
    def __init__(self, model, age, name):
        super().__init__(model)
        self.age = age
        self.name = name

    def step(self):
        print(f"My name is {self.name} and I am {self.age} years old")
        self.age += 1
