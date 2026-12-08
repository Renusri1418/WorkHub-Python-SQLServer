
from abc import ABC, abstractmethod


class PlantService(ABC):

    @abstractmethod
    def add_plant(self, plant):
        pass

    @abstractmethod
    def get_plant_by_id(self, plant_id):
        pass

    @abstractmethod
    def update_plant(self, plant):
        pass

    @abstractmethod
    def delete_plant(self, plant_id):
        pass

    @abstractmethod
    def get_all_plants(self):
        pass
