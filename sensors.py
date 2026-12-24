import random
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
   
    name: str
    unit: str
    value: float
    min_value: float
    max_value: float

    def __str__(self):
        return f"{self.name}: {self.value} {self.unit}"


# Компоновщик: общий контракт для датчика и для группы датчиков
class SensorComponent(ABC):
    @abstractmethod
    def read(self):
        pass
        


class Sensor(SensorComponent, ABC):


    def __init__(self, name, unit, min_value, max_value):
       
        self._name = name
        self._unit = unit
        self._min = min_value
        self._max = max_value
        self._value = random.uniform(min_value, max_value)

    @property
    def name(self):
        return self._name

    @property
    def unit(self):
        return self._unit

    @property
    def value(self):
        return self._value

    def _random_step(self, share):
        # случайный шаг не больше share от всего диапазона датчика
        return (random.random() - 0.5) * (self._max - self._min) * share

    @abstractmethod
    def _next_value(self):
        """Каждый вид датчика сам решает, как меняется его значение"""

    def read(self):
        new_value = self._next_value()
        self._value = max(self._min, min(self._max, new_value))   # не выходим за границы
        return [Reading(self._name, self._unit, round(self._value, 1), self._min, self._max)]




class OutdoorTemperatureSensor(Sensor):
    TITLE = "Температура (улица)"

    def __init__(self):
        super().__init__(self.TITLE, "°C", -30, 35)

    def _next_value(self):
        return self._value + self._random_step(0.05)


class IndoorTemperatureSensor(Sensor):
    TITLE = "Температура (помещение)"

    def __init__(self):
        super().__init__(self.TITLE, "°C", 15, 28)

    def _next_value(self):
        return self._value + self._random_step(0.02)  


class HumiditySensor(Sensor):
    TITLE = "Влажность"

    def __init__(self):
        super().__init__(self.TITLE, "%", 20, 100)

    def _next_value(self):
        return self._value + self._random_step(0.08)


class PressureSensor(Sensor):
    TITLE = "Давление"

    def __init__(self):
        super().__init__(self.TITLE, "мм рт. ст.", 730, 780)

    def _next_value(self):
        return self._value + self._random_step(0.01)  


class WindSensor(Sensor):
    TITLE = "Ветер"

    def __init__(self):
        super().__init__(self.TITLE, "м/с", 0, 20)

    def _next_value(self):
        # иногда бывают резкие порывы
        if random.random() < 0.2:
            return self._value + self._random_step(0.5)
        return self._value + self._random_step(0.05)


class SensorGroup(SensorComponent):
   

    def __init__(self, name="Группа датчиков"):
        self._name = name
        self._children = []

    @property
    def name(self):
        return self._name

    @property
    def children(self):
        return tuple(self._children)  

    def add(self, component):
        if not isinstance(component, SensorComponent):
            raise TypeError("В группу можно добавить только датчик или другую группу")
        self._children.append(component)

    def read(self):
        readings = []
        for child in self._children:
            readings += child.read()
        return readings
