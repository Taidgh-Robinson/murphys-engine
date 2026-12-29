from enum import Enum


# Typing Enum for behavior types
class BehaviorType(Enum):
    WALK = "walk"
    IDLE = "idle"
    REST = "rest"


class BehaviorStatus(Enum):
    START = "started"
    END = "finished"
    INT = "interupted"
