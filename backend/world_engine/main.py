from world_engine.world.world import World


def main():
    world = World(rng=42)
    world.run_for(20)
    for event in world.event_history.history.values():
        print(event)
