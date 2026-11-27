"""Общие правила запуска и расхода топлива."""

from abc import ABC
from math import isclose

from homework_05.exceptions import LowFuelError, NotEnoughFuel


class Vehicle(ABC):
    def __init__(
        self, weight: float = 0, fuel: float = 0, fuel_consumption: float = 0
    ):
        self.weight = weight
        self.started = False
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption

    def start(self) -> None:
        if self.started:
            return
        if self.fuel <= 0:
            raise LowFuelError("Для запуска нужно топливо.")
        self.started = True

    def move(self, distance: float) -> None:
        if distance < 0:
            raise ValueError("Расстояние должно быть неотрицательным.")

        required_fuel = distance * self.fuel_consumption
        # Например, в float результат 3 * 0.1 немного больше 0.3.
        if isclose(required_fuel, self.fuel, rel_tol=1e-12):
            self.fuel = 0
        elif required_fuel > self.fuel:
            raise NotEnoughFuel("Топлива не хватит на заданное расстояние.")
        else:
            self.fuel -= required_fuel
