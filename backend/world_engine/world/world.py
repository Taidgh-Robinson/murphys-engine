from mesa import Model

from world_engine.agents.human import Human


class World(Model):
    def __init__(self, rng=None):
        super().__init__(rng=rng)
        Human.create_agents(
            model=self,
            n=15,
            name=[
                self.random.choice(["Bob", "Alice", "Billy", "Allie"])
                for _ in range(15)
            ],
            age=[self.random.choice([1, 17, 19, 56]) for _ in range(15)],
        )

    def step(self):
        self.agents.shuffle_do("step")
