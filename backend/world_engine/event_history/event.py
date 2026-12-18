from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class Event:
    id: UUID = field(default_factory=uuid4)
    caused_by: list[UUID] = None
    # Agent responsible for the event, if one
    owner: UUID | None = None
    description: str = ""
    step: int = 999999
