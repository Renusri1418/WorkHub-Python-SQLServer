
from dao.plant_service import IPlantService
from util.database_context import DatabaseContext


class PlantDBService(IPlantService):

    def get_plant_by_id(self, plant_id):
        query = """
            SELECT PlantID, PlantName, City
            FROM Plant WHERE PlantID = ?
        """
        rows = DatabaseContext.fetch_all(query, (plant_id,))
        if not rows:
            raise ValueError(f"Plant {plant_id} not found.")
        return rows[0]

    def get_all_plants(self):
        return DatabaseContext.fetch_all(
            "SELECT PlantID, PlantName, City FROM Plant"
        )

    def add_plant(self, plant_data):
        query = """
            INSERT INTO Plant (PlantName, City)
            OUTPUT INSERTED.PlantID
            VALUES (?, ?)
        """
        result = DatabaseContext.fetch_one(
            query, (plant_data.plant_name, plant_data.city)
        )
        return result[0]

    def update_plant(self, plant_data):
        query = """
            UPDATE Plant SET PlantName = ?, City = ?
            WHERE PlantID = ?
        """
        result = DatabaseContext.execute_query(
            query,
            (plant_data.plant_name, plant_data.city, plant_data.plant_id)
        )
        if result == 0:
            raise ValueError("Plant not found.")
        return True

    def delete_plant(self, plant_id):
        self.get_plant_by_id(plant_id)
        DatabaseContext.execute_query(
            "DELETE FROM Plant WHERE PlantID = ?", (plant_id,)
        )
        return True
