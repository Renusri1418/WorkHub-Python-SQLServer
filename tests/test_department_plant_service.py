
import unittest

from entity.department import Department
from entity.plant import Plant
from dao.department_service_impl import DepartmentService
from dao.plant_service_impl import PlantService


class TestDepartmentService(unittest.TestCase):

    def setUp(self):
        self.service = DepartmentService()
        self.department = Department(1, "HR", 1)

    def test_add_department(self):
        self.service.add_department(self.department)
        self.assertEqual(len(self.service.get_all_departments()), 1)

    def test_get_department(self):
        self.service.add_department(self.department)
        result = self.service.get_department_by_id(1)
        self.assertEqual(result.department_name, "HR")

    def test_update_department(self):
        self.service.add_department(self.department)
        updated = Department(1, "Finance", 1)
        self.service.update_department(updated)
        self.assertEqual(
            self.service.get_department_by_id(1).department_name,
            "Finance"
        )

    def test_delete_department(self):
        self.service.add_department(self.department)
        self.service.delete_department(1)
        self.assertEqual(self.service.get_all_departments(), [])


class TestPlantService(unittest.TestCase):

    def setUp(self):
        self.service = PlantService()
        self.plant = Plant(1, "Chennai Plant", "Chennai")

    def test_add_plant(self):
        self.service.add_plant(self.plant)
        self.assertEqual(len(self.service.get_all_plants()), 1)

    def test_get_plant(self):
        self.service.add_plant(self.plant)
        result = self.service.get_plant_by_id(1)
        self.assertEqual(result.plant_name, "Chennai Plant")

    def test_update_plant(self):
        self.service.add_plant(self.plant)
        updated = Plant(1, "Bangalore Plant", "Bangalore")
        self.service.update_plant(updated)
        self.assertEqual(
            self.service.get_plant_by_id(1).plant_name,
            "Bangalore Plant"
        )

    def test_delete_plant(self):
        self.service.add_plant(self.plant)
        self.service.delete_plant(1)
        self.assertEqual(self.service.get_all_plants(), [])


if __name__ == "__main__":
    unittest.main()
