import os
import yaml

def load_config():
    path = os.path.join(os.path.dirname(__file__), "config.yaml")
    with open(path, "r") as file:
        return yaml.safe_load(file)