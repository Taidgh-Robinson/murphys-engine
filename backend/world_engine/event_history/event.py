from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from world_engine.enums import BehaviorStatus

if TYPE_CHECKING:
    from uuid import UUID

    from world_engine.agents.base_agent import BaseAgent
    from world_engine.enums import BehaviorType


def generate_base_behavior_description(
    agent: BaseAgent, phrase: BehaviorStatus.START, behavior_type: BehaviorType
):

    match phrase:
        case BehaviorStatus.START | BehaviorStatus.END:
            return (
                f"{agent.base_attributes.name} {phrase.value} {behavior_type.value}ing"
            )
        case BehaviorStatus.INT:
            return f"{agent.base_attributes.name} had their {behavior_type.value} {phrase.value}"
        case _:
            return "This case is not yet supported"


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
