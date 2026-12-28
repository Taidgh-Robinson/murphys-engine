from __future__ import annotations

from typing import TYPE_CHECKING

import py_trees

from world_engine.attributes.status_attr import Statuses
from world_engine.behaviors.base_behavior import BaseBehavior
from world_engine.config.logger import logger
from world_engine.constants import BehaviorType

if TYPE_CHECKING:
    from world_engine.agents.base_agent import BaseAgent


class Idle(BaseBehavior):
    def __init__(self, agent: BaseAgent):
        super().__init__(name="Idle", agent=agent, behavior_type=BehaviorType.IDLE)

    def initialise(self):
        logger.info(
            f"Agent [{self.agent.base_attributes.id}] {self.agent.base_attributes.name} will Idle"
        )

        self.agent.status.status = Statuses.IDLE
        super().initialise()

    def update(self):
        return py_trees.common.Status.SUCCESS
