import random

from world_engine.attributes.status_attr import Statuses
from world_engine.config.logger import logger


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
