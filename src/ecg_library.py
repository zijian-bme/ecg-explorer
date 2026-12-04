
import json
from pathlib import Path

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "ecg_metadata.json"
)

def load_ecg_library():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def get_ecg_names(library):
    return {
        key: value["name"]
        for key, value in library.items()
    }
