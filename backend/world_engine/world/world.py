from mesa import Model

from world_engine.agents.animals.cat import Cat
from world_engine.agents.animals.dog import Dog
from world_engine.agents.human import Human
from world_engine.data_loaders.cat_name_dl import get_cat_name
from world_engine.data_loaders.dog_name_dl import get_dog_name
from world_engine.data_loaders.human_name_dl import get_human_name
from world_engine.event_history.event_history import EventHistory


class World(Model):
    def __init__(self, rng=None):
        super().__init__(rng=rng)
        self.event_history = EventHistory()
        Human.create_agents(
            model=self,
            n=15,
            name=[get_human_name() for _ in range(15)],
            age=[self.random.choice([1, 17, 19, 56]) for _ in range(15)],
        )

        Cat.create_agents(
            model=self,
            n=4,
            name=[get_cat_name() for _ in range(4)],
        )
        """
        Dog.create_agents(
            model=self,
            n=4,
            name=[get_dog_name() for _ in range(4)],
        )
        """

    def step(self):
        self.agents.shuffle_do("step")
