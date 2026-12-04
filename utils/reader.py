import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def read_users_csv():
    with (DATA_DIR / "users.csv").open(newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)

def read_productos_json():
    with (DATA_DIR / "products.json").open() as file:
        return json.load(file)