import random

import pandas as pd


def get_human_name():
    df = pd.read_json(
        "/Users/taidghrobinson/murphys-engine/backend/world_engine/datasets/First_Names.json"
    )
    first_name = random.choice(list(df[0]))
    df = pd.read_json(
        "/Users/taidghrobinson/murphys-engine/backend/world_engine/datasets/Last_Names.json"
    )
    last_name = random.choice(list(df[0]))

    return f"{first_name} {last_name}"
