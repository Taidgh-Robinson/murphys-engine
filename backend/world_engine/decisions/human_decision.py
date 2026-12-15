from __future__ import annotations

import random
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

if TYPE_CHECKING:
    from world_engine.agents.human import Human


def should_keep_eating(agent):
    if (
        agent.status.status == Statuses.SLEEPING
        and agent.needs.energy < HUMAN_SLEEP_UNTIL
    ):
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} will continue sleeping"
        )
        return True
    return False


def should_eat(agent):
    if (
        agent.needs.energy <= HUMAN_SLEEP_TRIGGER
        and random.randint(0, HUMAN_SLEEP_TRIGGER + 10) > agent.needs.energy
    ):
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to sleep"
        )
        return True

    return False


def should_keep_walking(agent):
    if agent.status.status == Statuses.WALKING and agent.travel_attr.distance > 0:
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} will continue walking to {agent.travel_attr.end_location}"
        )
        return True
    return False


def should_walk(agent):
    if random.randint(0, 80) > 60:
        # TODO: Update this to do better decision making when walking
        el = random.choice(["School", "Work", "Playground"])
        d = random.choice([3, 6, 9])
        agent.travel_attr.end_location = el
        agent.travel_attr.distance = d

        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to walk to {el}: {d}km away"
        )
        return True

    return False


def choose(agent: Human):
    if should_keep_eating(agent):
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    if should_keep_walking(agent):
        return Walk(HUMAN_WALK_SPEED)

    if should_eat(agent):
        return Rest(HUMAN_ENERGY_GAIN_PER_SLEEP_STEP)

    if should_walk(agent):
        return Walk(HUMAN_WALK_SPEED)

    logger.info(
        f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to idle"
    )
    return Idle()
