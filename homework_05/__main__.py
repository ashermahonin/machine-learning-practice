"""Пример поездки и загрузки самолёта."""

from homework_05.car import Car
from homework_05.engine import Engine
from homework_05.exceptions import CargoOverload
from homework_05.plane import Plane


def main():
    car = Car(weight=1_400, fuel=12, fuel_consumption=0.1)
    car.set_engine(Engine(volume=1.6, pistons=4))
    car.start()
    car.move(120)
    print("Двигатель автомобиля:", car.engine)
    print("В баке после 120 км:", car.fuel)

    plane = Plane(weight=10_000, fuel=500, fuel_consumption=2, max_cargo=800)
    plane.load_cargo(300)
    plane.load_cargo(500)
    try:
        plane.load_cargo(1)
    except CargoOverload as error:
        print(error)
    print("Выгрузили груза, кг:", plane.remove_all_cargo())
    print("Осталось груза, кг:", plane.cargo)


if __name__ == "__main__":
    main()
