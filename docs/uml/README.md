# UML-диаграммы проекта

## Диаграмма классов

```mermaid
%%{init: {'theme': 'dark'}}%%
classDiagram
    direction LR
    class ConsoleApp {
        +run()
    }
    class WeatherSystem {
        +add_station()
        +measure_all()
        +save_report()
    }
    class StationFactory {
        +create()
    }
    class WeatherStation {
        +measure()
    }
    class SensorComponent {
        <<abstract>>
        +read()*
    }
    class SensorGroup {
        +add()
        +read()
    }
    class Sensor {
        <<abstract>>
        +read()
    }
    class ConcreteSensors["Датчики (Темп / Влажность / Давление / Ветер)"]
    class Subject {
        +attach()
        +notify()
    }
    class Observer {
        <<abstract>>
        +update()*
    }
    class Journal {
        +update()
    }
    class Aggregator {
        +update()
    }
    class ReportExporter {
        <<abstract>>
        +export()
    }

    ConsoleApp *--> WeatherSystem : управляет
    WeatherSystem ..> StationFactory : создаёт через
    WeatherSystem o--> WeatherStation : хранит
    WeatherSystem *--> Journal : ведёт
    WeatherSystem *--> Aggregator : считает
    WeatherSystem ..> ReportExporter : экспортирует

    StationFactory ..> WeatherStation : собирает
    Subject <|-- WeatherStation
    WeatherStation *--> SensorGroup : содержит

    SensorComponent <|-- SensorGroup
    SensorComponent <|-- Sensor
    SensorGroup o--> SensorComponent : объединяет
    Sensor <|-- ConcreteSensors

    Subject --> Observer : уведомляет
    Observer <|-- Journal
    Observer <|-- Aggregator
```

## Диаграмма последовательности

```mermaid
%%{init: {'theme': 'dark'}}%%
sequenceDiagram
    actor User as Пользователь
    participant App as Консоль (ConsoleApp)
    participant System as Система (WeatherSystem)
    participant Station as Станция (WeatherStation)
    participant Sensors as Датчики (SensorGroup)
    participant Sub as Журнал и статистика

    Note over User, Sub: Добавление новой метеостанции
    User->>App: Команда добавить станцию
    App->>System: add_station(имя, датчики)
    System->>Station: Создать станцию и подписать наблюдателей

    Note over User, Sub: Автоматический первый замер
    System->>Station: measure("added")
    Station->>Sensors: Опросить датчики read()
    Sensors-->>Station: Вернуть показания (Reading)
    Station->>Sub: Уведомить update(event)
    System-->>App: Вернуть готовую станцию
    App-->>User: Вывести показания на экран
```
