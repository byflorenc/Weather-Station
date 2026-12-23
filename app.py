from report import TextReportExporter, CsvReportExporter
from station import SensorFactory
from system import WeatherSystem


class ConsoleApp:
    

    MENU = """
=== Погодные наблюдения ===
1. Добавить станцию
2. Показать станции
3. Сделать замер всех станций
4. Сводка
5. Журнал
6. Сохранить отчёт (txt)
7. Сохранить отчёт (csv)
0. Выход"""

    def __init__(self):
        self.system = WeatherSystem()
    
        self.actions = {
            "1": self.add_station,
            "2": self.show_stations,
            "3": self.measure_all,
            "4": self.show_report,
            "5": self.show_journal,
            "6": lambda: self.save_report(TextReportExporter()),
            "7": lambda: self.save_report(CsvReportExporter()),
        }

    def add_station(self):
        name = input("Название станции: ").strip()
        if not name:
            print("Название не может быть пустым")
            return
        available = SensorFactory.available()
        for number, (key, title) in enumerate(available, 1):
            print(f"  {number}. {title}")
        answer = input("Номера датчиков через пробел: ").split()
        if not answer or not all(a.isdigit() and 1 <= int(a) <= len(available) for a in answer):
            print("Нужно ввести номера из списка")
            return
        keys = [available[int(a) - 1][0] for a in answer]
        station = self.system.add_station(name, keys)
        print("Станция добавлена. Значения датчиков:")
        print(station)

    def show_stations(self):
        if not self.system.stations:
            print("Станций пока нет")
        for station in self.system.stations:
            print(station)

    def measure_all(self):
        self.system.measure_all()
        print("Замер выполнен")

    def show_report(self):
        print(self.system.report_text())

    def show_journal(self):
        entries = self.system.journal.entries
        if not entries:
            print("Событий пока нет")
        for entry in reversed(entries[-20:]):
            print(entry)

    def save_report(self, exporter):
        filename = self.system.save_report(exporter)
        print("Отчёт сохранён в " + filename)

    def run(self):
        while True:
            print(self.MENU)
            choice = input("Выберите пункт: ").strip()
            if choice == "0":
                break
            action = self.actions.get(choice)
            if action:
                action()
            else:
                print("Нет такого пункта")


if __name__ == "__main__":
    ConsoleApp().run()
