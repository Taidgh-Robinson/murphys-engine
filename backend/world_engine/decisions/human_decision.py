from __future__ import annotations

from typing import TYPE_CHECKING

from world_engine.actions.idle import Idle
from world_engine.actions.rest import Rest
from world_engine.actions.walk import Walk
from world_engine.attributes.status_attr import Statuses
from world_engine.config.logger import logger
from world_engine.constants import (
    HUMAN_ENERGY_GAIN_PER_SLEEP_STEP,
    HUMAN_SLEEP_TRIGGER,
    HUMAN_SLEEP_UNTIL,
    HUMAN_WALK_SPEED,
)
from world_engine.decisions.conditions.resting import should_keep_sleeping, should_sleep
from world_engine.decisions.conditions.walking import should_keep_walking, should_walk

if TYPE_CHECKING:
    from world_engine.agents.human import Human


def choose(agent: Human):
    if should_keep_sleeping(agent, HUMAN_SLEEP_UNTIL):
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    if should_keep_walking(agent):
        return Walk(HUMAN_WALK_SPEED)

    if should_sleep(agent, HUMAN_SLEEP_TRIGGER):
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    if should_walk(agent):
        return Walk(HUMAN_WALK_SPEED)

    logger.info(
        f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to idle"
    )
    return Idle()
