import py_trees

from world_engine.behaviors.idle import Idle
from world_engine.behaviors.rest import rest_sequence


def create_cat_tree(agent):
    root = py_trees.composites.Selector(
        name="Cat",
        memory=False,
        children=[rest_sequence(agent, 150, 8, 190), Idle(agent)],
    )

    return py_trees.trees.BehaviourTree(root)
