"""Самолёт с ограничением массы груза."""

from math import isclose

from homework_05.base import Vehicle
from homework_05.exceptions import CargoOverload


class Plane(Vehicle):
    def __init__(
        self,
        weight: float = 0,
        fuel: float = 0,
        fuel_consumption: float = 0,
        max_cargo: float = 0,
    ):
        super().__init__(weight, fuel, fuel_consumption)
        self.cargo = 0
        self.max_cargo = max_cargo

    def load_cargo(self, weight: float) -> None:
        if weight < 0:
            raise ValueError("Вес груза должен быть неотрицательным.")

        total_weight = self.cargo + weight
        if total_weight > self.max_cargo:
            if not isclose(total_weight, self.max_cargo, rel_tol=1e-12):
                raise CargoOverload("Превышен предел загрузки самолёта.")
            total_weight = self.max_cargo
        self.cargo = total_weight

    def remove_all_cargo(self) -> float:
        removed = self.cargo
        self.cargo = 0
        return removed
