from __future__ import annotations
from world_engine.step_update.step_update import StepUpdate
from world_engine.config.logger import logger
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from world_engine.agents.human import Human


class HumanStepUpdate(StepUpdate):
    def execute(self, agent: Human):
        agent.needs.energy -= 5
