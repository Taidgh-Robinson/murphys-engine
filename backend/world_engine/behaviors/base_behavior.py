from __future__ import annotations

from typing import TYPE_CHECKING

import py_trees
from py_trees.common import Status as py_trees_status

from world_engine.config.logger import logger
from world_engine.event_history.event import Event

if TYPE_CHECKING:
    from uuid import UUID

    from world_engine.agents.base_agent import BaseAgent


def generate_base_behavior_description(agent: BaseAgent, type, behavior_type):
    return f"{agent.base_attributes.name} is going to {type} {behavior_type.value}"


class BaseBehavior(py_trees.behaviour.Behaviour):
    def __init__(self, name: str, agent: BaseAgent, behavior_type):
        super().__init__(name=name)
        self.agent = agent
        self.behavior_type = behavior_type
        self.start_event_id: UUID | None = None

    def initialise(self):
        event = Event()
        event.step = self.agent.model.steps
        event.owner = self.agent.base_attributes.id
        event.description = generate_base_behavior_description(
            self.agent, "start", self.behavior_type
        )
        self.start_event_id = event.id
        self.agent.model.event_history.add_event(event)

    def terminate(self, new_status: py_trees_status):
        if self.start_event_id is None:
            return

        match new_status:
            case py_trees_status.SUCCESS:
                event = Event()
                event.step = self.agent.model.steps
                event.owner = self.agent.base_attributes.id
                event.description = generate_base_behavior_description(
                    self.agent, "end", self.behavior_type
                )
                event.caused_by = [self.start_event_id]
                self.start_event_id = None
                self.agent.model.event_history.add_event(event)
            case py_trees_status.INVALID:
                event = Event()
                event.step = self.agent.model.steps
                event.owner = self.agent.base_attributes.id
                event.description = generate_base_behavior_description(
                    self.agent, "end", self.behavior_type
                )
                event.caused_by = [self.start_event_id]
                self.start_event_id = None
                self.agent.model.event_history.add_event(event)
            case _:
                logger.info(
                    f"We have not yet implemented terminate behavior on status: {new_status}"
                )
