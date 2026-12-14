import random

import pandas as pd


def get_dog_name():
    df = pd.read_csv(
        "/Users/taidghrobinson/murphys-engine/backend/world_engine/datasets/Seattle_Pet_Licenses.csv"
    )
    dogs = df[df["Species"] == "Dog"]
    return random.choice(list(dogs["Name"]))
