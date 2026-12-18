import py_trees

from world_engine.behaviors.idle import Idle
from world_engine.behaviors.rest import rest_sequence


def create_cat_tree(agent, sleep_trigger: int, energy_gain: int, sleep_until: int):
    root = py_trees.composites.Selector(
        name="Cat",
        memory=False,
        children=[
            rest_sequence(agent, sleep_trigger, energy_gain, sleep_until),
            Idle(agent),
        ],
    )

    return py_trees.trees.BehaviourTree(root)
