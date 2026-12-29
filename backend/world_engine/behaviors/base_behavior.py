from __future__ import annotations

from typing import TYPE_CHECKING

import py_trees
from py_trees.common import Status as py_trees_status

from world_engine.config.logger import logger
from world_engine.enums import BehaviorStatus
from world_engine.event_history.event import generate_behavior_event

if TYPE_CHECKING:
    from uuid import UUID

    from world_engine.agents.base_agent import BaseAgent


class BaseBehavior(py_trees.behaviour.Behaviour):
    def __init__(self, name: str, agent: BaseAgent, behavior_type):
        super().__init__(name=name)
        self.agent = agent
        self.behavior_type = behavior_type
        self.start_event_id: UUID | None = None

    def initialise(self):
        event = generate_behavior_event(
            self.agent, self.behavior_type, BehaviorStatus.START, None
        )
        self.start_event_id = event.id
        self.agent.model.event_history.add_event(event)

    def terminate(self, new_status: py_trees_status):
        if self.start_event_id is None:
            return

        match new_status:
            case py_trees_status.SUCCESS:
                event = generate_behavior_event(
                    self.agent,
                    self.behavior_type,
                    BehaviorStatus.END,
                    self.start_event_id,
                )
                self.start_event_id = None
                self.agent.model.event_history.add_event(event)
            case py_trees_status.INVALID:
                event = generate_behavior_event(
                    self.agent,
                    self.behavior_type,
                    BehaviorStatus.INT,
                    self.start_event_id,
                )
                self.start_event_id = None
                self.agent.model.event_history.add_event(event)
            case _:
                logger.info(
                    f"We have not yet implemented terminate behavior on status: {new_status}"
                )
