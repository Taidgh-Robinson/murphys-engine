from dataclasses import dataclass


# Used to track where an agent is going + how far they have to go
@dataclass
class TravelAttr:
    distance: int = None
    end_location: str = None
