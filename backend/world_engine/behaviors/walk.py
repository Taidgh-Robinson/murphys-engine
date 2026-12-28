from __future__ import annotations

from typing import TYPE_CHECKING

import py_trees

from world_engine.attributes.status_attr import Statuses
from world_engine.behaviors.base_behavior import BaseBehavior
from world_engine.config.logger import logger
from world_engine.constants import BehaviorType

if TYPE_CHECKING:
    from world_engine.agents.base_agent import BaseAgent


class ShouldWalk(py_trees.behaviour.Behaviour):
    def __init__(self, agent: BaseAgent):
        super().__init__(name="Should Walk?")
        self.agent = agent

    def update(self):
        if self.agent.random.randint(0, 80) > 60:
            # TODO: Update this to do better decision making when walking
            el = self.agent.random.choice(["School", "Work", "Playground"])
            d = self.agent.random.choice([3, 6, 9])
            self.agent.travel_attr.end_location = el
            self.agent.travel_attr.distance = d

            logger.info(
                f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} has decided to walk to {el}: {d}km away"
            )
            return py_trees.common.Status.SUCCESS

        return py_trees.common.Status.FAILURE


class Walk(BaseBehavior):
    def __init__(self, agent: BaseAgent, speed: int):
        super().__init__(name="Walk", agent=agent, behavior_type=BehaviorType.WALK)
        self.speed = speed

    def initialise(self):
        logger.info(
            f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} will start walking"
        )

        self.agent.status.status = Statuses.WALKING
        super().initialise()

    def update(self):
        if self.status == py_trees.common.Status.RUNNING:
            logger.info(
                f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} will continue walking to {self.agent.travel_attr.end_location}"
            )

        self.agent.travel_attr.distance = max(
            0, self.agent.travel_attr.distance - self.speed
        )

        if self.agent.travel_attr.distance == 0:
            logger.info(
                f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} has arrived at {self.agent.travel_attr.end_location}"
            )
            return py_trees.common.Status.SUCCESS

        return py_trees.common.Status.RUNNING


def walk_sequence(agent, speed: int):
    return py_trees.composites.Sequence(
        name="Rest Sequence",
        memory=True,
        children=[
            ShouldWalk(agent),
            Walk(agent, speed),
        ],
    )
