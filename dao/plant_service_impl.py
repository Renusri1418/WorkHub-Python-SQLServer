
from dao.plant_service import IPlantService


class PlantService(IPlantService):

    def __init__(self):
        self._plants = {}

    def get_plant_by_id(self, plant_id):
        if plant_id not in self._plants:
            raise ValueError(f"Plant {plant_id} not found.")
        return self._plants[plant_id]

    def get_all_plants(self):
        return list(self._plants.values())

    def add_plant(self, plant_data):
        plant_id = plant_data.plant_id

        if plant_id is None or plant_id in self._plants:
            raise ValueError("Invalid or duplicate plant ID.")

        self._plants[plant_id] = plant_data
        return plant_data

    def update_plant(self, plant_data):
        plant_id = plant_data.plant_id

        if plant_id not in self._plants:
            raise ValueError("Plant not found.")

        self._plants[plant_id] = plant_data
        return plant_data

    def delete_plant(self, plant_id):
        plant = self.get_plant_by_id(plant_id)
        del self._plants[plant_id]
        return plant
