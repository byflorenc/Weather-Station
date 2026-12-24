from observers import Subject, Event
from sensors import (SensorGroup, OutdoorTemperatureSensor, IndoorTemperatureSensor,
                     HumiditySensor, PressureSensor, WindSensor)


class WeatherStation(Subject):
    """Метеостанция. Наследует Subject, поэтому на неё можно подписаться."""

    def __init__(self, name):
        super().__init__()
        self._name = name
        self._sensors = SensorGroup(name)
        self._last = []

    @property
    def name(self):
        return self._name

    @property
    def last(self):
        return tuple(self._last)

    def add_sensor(self, sensor):
        self._sensors.add(sensor)

    def measure(self, kind="reading"):
        self._last = self._sensors.read()
        self.notify(Event(kind, self._name, self._last))
        return self._last

    def __str__(self):
        return self._name + "\n" + "\n".join("  " + str(r) for r in self._last)


class SensorFactory:
    _types = {
        "temp-outdoor": OutdoorTemperatureSensor,
        "temp-indoor": IndoorTemperatureSensor,
        "humidity": HumiditySensor,
        "pressure": PressureSensor,
        "wind": WindSensor,
    }

    @staticmethod
    def create(sensor_type):
        if sensor_type not in SensorFactory._types:
            raise ValueError("Неизвестный датчик: " + sensor_type)
        return SensorFactory._types[sensor_type]()

    @staticmethod
    def available():
        """Список пар (ключ, название) для меню"""
        return [(key, cls.TITLE) for key, cls in SensorFactory._types.items()]


class StationFactory:
    @staticmethod
    def create(name, sensor_types):
        station = WeatherStation(name)
        temperatures = SensorGroup("Температура")   
        for sensor_type in sensor_types:
            sensor = SensorFactory.create(sensor_type)
            if sensor_type.startswith("temp-"):
                temperatures.add(sensor)            
            else:
                station.add_sensor(sensor)          
        if temperatures.children:                  
            station.add_sensor(temperatures)        
        return station