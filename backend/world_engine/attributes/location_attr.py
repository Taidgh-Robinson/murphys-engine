from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

if TYPE_CHECKING:
    from world_engine.agents.base_agent import BaseAgent


@dataclass
class LoactionAttr:
    # Coordinates
    x: int
    y: int

    name: str

    id: UUID = field(default_factory=uuid4)
    agents_at_location: dict[UUID, BaseAgent] = field(default_factory=dict)
