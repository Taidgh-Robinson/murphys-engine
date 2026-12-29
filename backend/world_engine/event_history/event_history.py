from uuid import UUID

from world_engine.event_history.event import Event


class EventHistory:
    def __init__(self):
        self.history: dict[UUID, Event] = {}

    def add_event(self, event: Event):
        self.history[event.id] = event

    def get_events_by_step(self, step: int):
        event_list = list(self.history.values())
        return [x for x in event_list if x.step == step]
