from __future__ import annotations

from typing import TYPE_CHECKING

import py_trees

from world_engine.attributes.status_attr import Statuses
from world_engine.behaviors.base_behavior import BaseBehavior
from world_engine.config.logger import logger
from world_engine.constants import BehaviorType

if TYPE_CHECKING:
    from world_engine.agents.base_agent import BaseAgent


class ShouldRest(py_trees.behaviour.Behaviour):
    def __init__(self, agent: BaseAgent, sleep_trigger: int):
        super().__init__(name="ShouldRest?")
        self.agent = agent
        self.sleep_trigger = sleep_trigger

    def update(self):
        if (
            self.agent.needs.energy <= self.sleep_trigger
            and self.agent.random.randint(0, self.sleep_trigger + 10)
            > self.agent.needs.energy
        ):
            return py_trees.common.Status.SUCCESS

        return py_trees.common.Status.FAILURE


class Rest(BaseBehavior):
    def __init__(self, agent: BaseAgent, energy_gain: int, sleep_until: int):
        super().__init__(name="Rest", agent=agent, behavior_type=BehaviorType.REST)
        self.energy_gain = energy_gain
        self.sleep_until = sleep_until

    def initialise(self):
        logger.info(
            f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} will start sleeping"
        )

        self.agent.status.status = Statuses.SLEEPING
        super().initialise()

    def update(self):
        if self.status == py_trees.common.Status.RUNNING:
            logger.info(
                f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} will continue sleeping"
            )

        self.agent.needs.energy = min(100, self.agent.needs.energy + self.energy_gain)

        if self.agent.needs.energy >= self.sleep_until:
            return py_trees.common.Status.SUCCESS

        return py_trees.common.Status.RUNNING


def rest_sequence(agent, sleep_trigger, energy_gain, sleep_until):
    return py_trees.composites.Sequence(
        name="Rest Sequence",
        memory=True,
        children=[
            ShouldRest(agent, sleep_trigger),
            Rest(agent, energy_gain, sleep_until),
        ],
    )
