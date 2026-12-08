class Plant:
    def __init__(self, plant_id, plant_name, city):
        self.plant_id = plant_id
        self.plant_name = plant_name
        self.city = city    
    def __str__(self):
        return (
            f"Plant ID: {self.plant_id}," 
            f"Plant Name: {self.plant_name}," 
            f"City: {self.city}"
        )
