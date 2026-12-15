import random

import pandas as pd


def get_cat_name():
    df = pd.read_csv(
        "/Users/taidghrobinson/murphys-engine/backend/world_engine/datasets/Seattle_Pet_Licenses.csv"
    )
    cats = df[df["Species"] == "Cat"]
    return random.choice(list(cats["Name"]))
