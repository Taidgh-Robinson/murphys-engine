import py_trees

from world_engine.behaviors.idle import Idle
from world_engine.behaviors.rest import rest_sequence
from world_engine.behaviors.walk import walk_sequence
from world_engine.constants import (
    HUMAN_ENERGY_GAIN_PER_SLEEP_STEP,
    HUMAN_SLEEP_TRIGGER,
    HUMAN_SLEEP_UNTIL,
    HUMAN_WALK_SPEED,
)


def create_human_tree(agent):
    root = py_trees.composites.Selector(
        name="Cat",
        memory=False,
        children=[
            rest_sequence(
                agent,
                HUMAN_SLEEP_TRIGGER,
                HUMAN_ENERGY_GAIN_PER_SLEEP_STEP,
                HUMAN_SLEEP_UNTIL,
            ),
            walk_sequence(agent, HUMAN_WALK_SPEED),
            Idle(agent),
        ],
    )

    return py_trees.trees.BehaviourTree(root)
