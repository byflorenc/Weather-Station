from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Event:
  
    kind: str            #
    station_name: str
    readings: list
    time: datetime = field(default_factory=datetime.now)



class Observer(ABC):
    @abstractmethod
    def update(self, event):
        pass
      


class Subject:
   

    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if not isinstance(observer, Observer):
            raise TypeError("Подписчик должен наследовать Observer")
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, event):
        for observer in self._observers:
            observer.update(event)


class Journal(Observer):
    """Подписчик 1: записывает все события"""

    def __init__(self):
        self._entries = []

    @property
    def entries(self):
        return tuple(self._entries)

    def update(self, event):
        time = event.time.strftime("%H:%M:%S")
        action = "Добавлена станция" if event.kind == "added" else "Замер"
        values = "; ".join(str(r) for r in event.readings)
        self._entries.append(f"{time} · {action} «{event.station_name}» · {values}")


class Statistics:
    """Статистика по одному датчику: хранит значения и считает мин, макс, среднее"""

    def __init__(self, name, unit, range_min, range_max):
        self.name = name
        self.unit = unit
        self._range_min = range_min
        self._range_max = range_max
        self._values = []

    def add(self, value):
        self._values.append(value)

    @property
    def count(self):
        return len(self._values)

    @property
    def minimum(self):
        return min(self._values)

    @property
    def maximum(self):
        return max(self._values)

    @property
    def average(self):
        return sum(self._values) / len(self._values)

    def bar(self, width=20):
    
        share = (self.average - self._range_min) / (self._range_max - self._range_min)
        filled = round(share * width)
        return "█" * filled + "░" * (width - filled) + f" диапазон {self._range_min}…{self._range_max}"


class Aggregator(Observer):
    pass

    def __init__(self):
        self._stats = {}

    @property
    def statistics(self):
        return list(self._stats.values())

    def update(self, event):
        for r in event.readings:
            if r.name not in self._stats:
                self._stats[r.name] = Statistics(r.name, r.unit, r.min_value, r.max_value)
            self._stats[r.name].add(r.value)