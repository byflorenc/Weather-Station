import csv
import io
from abc import ABC, abstractmethod


class ReportExporter(ABC):


    default_filename = "weather-report"

    @abstractmethod
    def render(self, statistics):
        pass
    

    def export(self, statistics, filename=None):
        filename = filename or self.default_filename
        with open(filename, "w", encoding="utf-8", newline="") as f:
            f.write(self.render(statistics))
        return filename


class TextReportExporter(ReportExporter):
    default_filename = "weather-report.txt"

    def render(self, statistics):
        if not statistics:
            return "Данных пока нет"
        lines = ["ОТЧЁТ ПО ПОГОДЕ", ""]
        for s in statistics:
            lines.append(f"{s.name} (замеров: {s.count})")
            lines.append(f"  мин {s.minimum}, макс {s.maximum}, среднее {s.average:.1f} {s.unit}")
            lines.append("  " + s.bar())    # полоска: визуализация
            lines.append("")
        return "\n".join(lines)

class CsvReportExporter(ReportExporter):
    default_filename = "weather-report.csv"

    def render(self, statistics):
        buffer = io.StringIO()
        writer = csv.writer(buffer, delimiter=";")
        writer.writerow(["Датчик", "Единица", "Замеров", "Мин", "Макс", "Среднее"])
        for s in statistics:
            writer.writerow([s.name, s.unit, s.count, s.minimum, s.maximum, round(s.average, 1)])
        return buffer.getvalue()
