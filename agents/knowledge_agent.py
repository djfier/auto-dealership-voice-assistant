# Knowledge Agent
import json

class KnowledgeAgent:
    def __init__(self, data_path="data/cars.json"):
        with open(data_path, "r") as f:
            self.data = json.load(f)

    def get_models_by_type(self, car_type: str):
        for category in self.data["cars"]:
            if category["type"].lower() == car_type.lower():
                return category["models"]
        return []
