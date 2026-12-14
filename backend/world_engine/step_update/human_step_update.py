from __future__ import annotations

from typing import TYPE_CHECKING

from world_engine.step_update.step_update import StepUpdate

if TYPE_CHECKING:
    from world_engine.agents.human import Human


class HumanStepUpdate(StepUpdate):
    def execute(self, agent: Human):
        agent.needs.energy -= 5
