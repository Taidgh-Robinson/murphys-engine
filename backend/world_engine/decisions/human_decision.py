from __future__ import annotations

import random
from typing import TYPE_CHECKING

from world_engine.actions.rest import Rest
from world_engine.config.logger import logger

if TYPE_CHECKING:
    from world_engine.agents.human import Human


def choose(agent: Human):
    if agent.needs.energy <= 50 and random.randint(0, 60) > agent.needs.energy:
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to sleep"
        )
        return Rest()
    return None
