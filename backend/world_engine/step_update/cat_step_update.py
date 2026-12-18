from __future__ import annotations

from typing import TYPE_CHECKING

from world_engine.constants import CAT_ENERGY_LOSS_PER_STEP
from world_engine.step_update.step_update import StepUpdate

if TYPE_CHECKING:
    from world_engine.agents.animals.cat import Cat


class CatStepUpdate(StepUpdate):
    def execute(self, agent: Cat):
        agent.needs.energy -= CAT_ENERGY_LOSS_PER_STEP
