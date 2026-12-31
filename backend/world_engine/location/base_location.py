from __future__ import annotations

import math
from typing import TYPE_CHECKING

from world_engine.attributes.location_attr import LoactionAttr

if TYPE_CHECKING:
    from world_engine.agents.base_agent import BaseAgent
    from world_engine.location.base_location import BaseLocation


class BaseLocation:
    def __init__(self, coords: tuple[int, int], name: str):
        self.attr: LoactionAttr = LoactionAttr(x=coords[0], y=coords[1], name=name)

    def dist(self, other: BaseLocation):
        dist = math.dist((self.attr.x, self.attr.y), (other.attr.x, other.attr.y))
        return math.floor(dist * 10) / 10

    def add_agent(self, agent: BaseAgent):
        self.attr.agents_at_location[agent.base_attributes.id] = agent

    def remove_agent(self, agent: BaseAgent):
        self.attr.agents_at_location.pop(agent.base_attributes.id, None)

    def agent_at_location(self, agent: BaseAgent) -> bool:
        return agent.base_attributes.id in self.attr.agents_at_location
