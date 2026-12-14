from __future__ import annotations

import random
from typing import TYPE_CHECKING

from world_engine.actions.idle import Idle
from world_engine.actions.rest import Rest
from world_engine.attributes.status_attr import Statuses
from world_engine.config.logger import logger
from world_engine.constants import (
    HUMAN_ENERGY_GAIN_PER_SLEEP_STEP,
    HUMAN_SLEEP_TRIGGER,
    HUMAN_SLEEP_UNTIL,
)

if TYPE_CHECKING:
    from world_engine.agents.human import Human


def choose(agent: Human):
    if (
        agent.status.status == Statuses.SLEEPING
        and agent.needs.energy < HUMAN_SLEEP_UNTIL
    ):
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} will continue sleeping"
        )
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    if (
        agent.needs.energy <= HUMAN_SLEEP_TRIGGER
        and random.randint(0, HUMAN_SLEEP_TRIGGER + 10) > agent.needs.energy
    ):
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to sleep"
        )
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    logger.info(
        f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to idle"
    )

    return Idle()
