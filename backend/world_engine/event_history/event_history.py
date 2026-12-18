from world_engine.event_history.event import Event


class EventHistory:
    def __init__(self):
        self.history: list[Event] = []

    def add_event(self, event: Event):
        self.history.append(event)

    def get_events_by_step(self, step: int):
        return [x for x in self.history if x.step == step]
