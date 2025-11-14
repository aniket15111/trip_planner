import pandas as pd
import os
def load_places(path="data/processed/places.csv"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"The file at {path} does not exist.")
    return pd.read_csv(path)

def load_raw_place(path="data/raw/place.csv"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"The file at {path} does not exist.")
    return pd.read_csv(path)