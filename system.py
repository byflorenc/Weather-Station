from observers import Journal, Aggregator
from report import TextReportExporter
from station import StationFactory


class WeatherSystem:
   

    def __init__(self):
        self._stations = []
        self._journal = Journal()
        self._aggregator = Aggregator()

    @property
    def stations(self):
        return tuple(self._stations)

    @property
    def journal(self):
        return self._journal

    @property
    def aggregator(self):
        return self._aggregator

    def add_station(self, name, sensor_types):
        station = StationFactory.create(name, sensor_types)
        station.attach(self._journal)
        station.attach(self._aggregator)
        self._stations.append(station)
        station.measure("added")
        return station

    def measure_all(self):
        for station in self._stations:
            station.measure()

    def report_text(self):
        return TextReportExporter().render(self._aggregator.statistics)

    def save_report(self, exporter):
     
        return exporter.export(self._aggregator.statistics)
