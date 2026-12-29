from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

if TYPE_CHECKING:
    from uuid import UUID

    from world_engine.agents.base_agent import BaseAgent
    from world_engine.constants import BehaviorType


def generate_base_behavior_description(
    agent: BaseAgent, phrase: str, behavior_type: BehaviorType
):
    return f"{agent.base_attributes.name} is going to {phrase} {behavior_type.value}"


@dataclass
class Event:
    id: UUID = field(default_factory=uuid4)
    caused_by: list[UUID] = None
    # Agent responsible for the event, if one
    owner: UUID | None = None
    description: str = ""
    step: int = 999999


def generate_behavior_event(
    agent: BaseAgent,
    behavior_type: BehaviorType,
    phrase: str,
    start_event_id: UUID | None,
) -> Event:
    event = Event()
    event.step = agent.model.steps
    event.owner = agent.base_attributes.id
    event.description = generate_base_behavior_description(agent, phrase, behavior_type)
    event.caused_by = [start_event_id]
    return event
