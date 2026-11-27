"""Ошибки при работе с транспортом."""


class LowFuelError(Exception):
    """В баке нет топлива для запуска."""


class NotEnoughFuel(Exception):
    """Топлива не хватает на заданное расстояние."""


class CargoOverload(Exception):
    """Груз превышает допустимый вес."""
