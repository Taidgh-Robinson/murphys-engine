import random

from world_engine.attributes.status_attr import Statuses
from world_engine.config.logger import logger


def should_keep_sleeping(agent, sleep_until):
    if agent.status.status == Statuses.SLEEPING and agent.needs.energy < sleep_until:
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} will continue sleeping"
        )
        return True
    return False


def should_sleep(agent, sleep_trigger):
    if (
        agent.needs.energy <= sleep_trigger
        and random.randint(0, sleep_trigger + 10) > agent.needs.energy
    ):
        logger.info(
            f"Agent [{agent.base_attributes.id}] {agent.base_attributes.name} has decided to sleep"
        )
        return True

    return False
