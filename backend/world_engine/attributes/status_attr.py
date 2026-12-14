from dataclasses import dataclass
from enum import StrEnum


# Will let me keep track of what something is doing so we can have events take longer than one step (although some will be one step long)
# E.x. If currently sleeping and not well rested, keep sleeping
class Statuses(StrEnum):
    SLEEPING = "sleeping"
    IDLE = "idle"
    WALKING = "walking"


@dataclass
class Status:
    status: Statuses = Statuses.IDLE
