"""Проверка классов транспорта через их открытые методы."""

import unittest

from homework_05.base import Vehicle
from homework_05.car import Car
from homework_05.engine import Engine
from homework_05.exceptions import CargoOverload, LowFuelError, NotEnoughFuel
from homework_05.plane import Plane


class VehicleTests(unittest.TestCase):
    def test_start_requires_fuel(self):
        vehicle = Vehicle()
        self.assertEqual(vehicle.weight, 0)
        self.assertEqual(vehicle.fuel_consumption, 0)
        with self.assertRaises(LowFuelError):
            vehicle.start()
        self.assertFalse(vehicle.started)

    def test_started_vehicle_can_be_started_again_after_fuel_is_gone(self):
        vehicle = Vehicle(fuel=3, fuel_consumption=1)
        vehicle.start()
        vehicle.move(3)
        vehicle.start()
        self.assertTrue(vehicle.started)
        self.assertEqual(vehicle.fuel, 0)

    def test_move_can_use_all_fuel_including_fractional_values(self):
        vehicle = Vehicle(fuel=0.3, fuel_consumption=0.1)
        vehicle.move(3)
        self.assertEqual(vehicle.fuel, 0)

    def test_shortage_does_not_change_fuel(self):
        vehicle = Vehicle(fuel=10, fuel_consumption=2)
        vehicle.move(2)
        self.assertEqual(vehicle.fuel, 6)
        with self.assertRaises(NotEnoughFuel):
            vehicle.move(4)
        self.assertEqual(vehicle.fuel, 6)
        with self.assertRaises(ValueError):
            vehicle.move(-1)
        self.assertEqual(vehicle.fuel, 6)

    def test_setting_engine_affects_only_one_car(self):
        car = Car(weight=1_400, fuel=5, fuel_consumption=1)
        other_car = Car()
        engine = Engine(volume=1.6, pistons=4)
        car.set_engine(engine)
        self.assertIsInstance(car, Vehicle)
        self.assertIs(car.engine, engine)
        self.assertIsNone(other_car.engine)
        car.start()
        car.move(1)
        self.assertEqual(car.fuel, 4)

    def test_cargo_limit_and_unloading(self):
        plane = Plane(weight=10_000, fuel=500, fuel_consumption=2, max_cargo=800)
        self.assertIsInstance(plane, Vehicle)
        self.assertEqual(plane.weight, 10_000)
        plane.load_cargo(300)
        plane.load_cargo(500)
        with self.assertRaises(CargoOverload):
            plane.load_cargo(1)
        with self.assertRaises(ValueError):
            plane.load_cargo(-1)
        self.assertEqual(plane.cargo, 800)
        self.assertEqual(plane.remove_all_cargo(), 800)
        self.assertEqual(plane.cargo, 0)
        self.assertEqual(plane.remove_all_cargo(), 0)

    def test_fractional_cargo_can_reach_limit(self):
        plane = Plane(max_cargo=0.3)
        plane.load_cargo(0.1)
        plane.load_cargo(0.2)
        self.assertEqual(plane.cargo, 0.3)
        with self.assertRaises(CargoOverload):
            plane.load_cargo(0.01)


if __name__ == "__main__":
    unittest.main(verbosity=2)
