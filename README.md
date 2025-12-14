# Decorator Pattern - Statistics Logger

## 📚 Projekt Szkolny

To jest projekt szkolny implementujący wzorzec projektowy **Dekorator** (Decorator Pattern) w języku Python dla funkcjonalności logowania statystyk.

## 📋 Opis Projektu

Projekt demonstruje zastosowanie wzorca Dekorator w dwóch wariantach:
- **Dekoratory obiektowe** - implementacja z użyciem klas i dziedziczenia
- **Dekoratory funkcyjne** - implementacja z użyciem dekoratorów funkcyjnych Python

### Klasy Bazowe

- `StatisticsLogger` - abstrakcyjna klasa bazowa (interfejs)
- `ExecutionTimesBaseStatistics` - konkretna implementacja przechowująca czasy wykonania

### Dekoratory Obiektowe

- `WithMeanStatisticsLogger` - wyświetla średnią (mean) czasów wykonania
- `WithSummaryStatisticsLogger` - wyświetla podsumowanie statystyk (count, sum, min, max)

### Dekoratory Funkcyjne

- `@with_mean_statistics` - dodaje wyświetlanie średniej
- `@with_summary_statistics` - dodaje wyświetlanie podsumowania statystyk
- `@with_mean_and_summary_statistics` - kombinacja obu powyższych

## 📁 Struktura Projektu

```
PingwinObiekt/
├── src/
│   ├── __init__.py
│   ├── base.py                 # Klasy bazowe
│   ├── object_decorators.py    # Dekoratory obiektowe
│   ├── function_decorators.py  # Dekoratory funkcyjne
│   └── client.py               # Kod kliencki (demonstracja)
├── tests/
│   ├── __init__.py
│   ├── test_base.py            # Testy klas bazowych
│   ├── test_object_decorators.py   # Testy dekoratorów obiektowych
│   └── test_function_decorators.py # Testy dekoratorów funkcyjnych
├── .github/
│   └── copilot-instructions.md
├── README.md
└── requirements.txt
```

## 🚀 Instalacja i Uruchomienie

### Wymagania

- Python 3.10+

### Instalacja

```bash
# Klonowanie repozytorium
git clone https://github.com/twoja-nazwa/decorator-pattern-statistics-logger.git
cd decorator-pattern-statistics-logger

# Opcjonalnie: utworzenie wirtualnego środowiska
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### Uruchomienie demonstracji

```bash
python -m src.client
```

### Uruchomienie testów

```bash
python -m pytest tests/ -v
# lub
python -m unittest discover tests/
```

## 💻 Przykład Użycia

### Dekoratory Obiektowe

```python
from src.base import ExecutionTimesBaseStatistics
from src.object_decorators import WithMeanStatisticsLogger, WithSummaryStatisticsLogger

# Dane testowe
times = [0.125, 0.089, 0.156, 0.201]

# Podstawowe statystyki
base_stats = ExecutionTimesBaseStatistics(times)
print(base_stats.display())

# Z dekoratorem średniej
with_mean = WithMeanStatisticsLogger(ExecutionTimesBaseStatistics(times))
print(with_mean.display())

# Łączenie dekoratorów
with_both = WithMeanStatisticsLogger(
    WithSummaryStatisticsLogger(
        ExecutionTimesBaseStatistics(times)
    )
)
print(with_both.display())
```

### Dekoratory Funkcyjne

```python
from src.base import ExecutionTimesBaseStatistics
from src.function_decorators import with_mean_statistics, with_summary_statistics

class MyStatistics(ExecutionTimesBaseStatistics):
    @with_mean_statistics
    @with_summary_statistics
    def display(self) -> str:
        return super().display()

stats = MyStatistics([0.125, 0.089, 0.156, 0.201])
print(stats.display())
```

## 📊 Diagram Klas

```
┌─────────────────────────┐
│   StatisticsLogger      │ (Abstract)
├─────────────────────────┤
│ + display(): str        │
│ + get_execution_times() │
└───────────┬─────────────┘
            │
            ├──────────────────────────────────────┐
            │                                      │
┌───────────▼───────────────────┐    ┌────────────▼────────────────┐
│ ExecutionTimesBaseStatistics  │    │ StatisticsLoggerDecorator   │
├───────────────────────────────┤    ├─────────────────────────────┤
│ - _execution_times: List      │    │ - _wrapped: StatisticsLogger│
├───────────────────────────────┤    ├─────────────────────────────┤
│ + display(): str              │    │ + get_execution_times()     │
│ + get_execution_times()       │    └──────────────┬──────────────┘
│ + add_execution_time()        │                   │
└───────────────────────────────┘         ┌─────────┴─────────┐
                                          │                   │
                              ┌───────────▼────────┐  ┌───────▼──────────────┐
                              │WithMeanStatistics  │  │WithSummaryStatistics │
                              │      Logger        │  │       Logger         │
                              ├────────────────────┤  ├──────────────────────┤
                              │ + display(): str   │  │ + display(): str     │
                              └────────────────────┘  └──────────────────────┘
```

## ✅ Kryteria Oceniania

| Kryterium | Punkty | Status |
|-----------|--------|--------|
| Implementacja diagramu klas | 3 pkt | ✅ |
| Implementacja dekoratorów - obiektowo | 4 pkt | ✅ |
| Implementacja dekoratorów - funkcyjnie | 4 pkt | ✅ |
| Testy dla implementacji diagramu klas | 2 pkt | ✅ |
| Czysty kod, typowanie | 2 pkt | ✅ |

## 📝 Licencja

Projekt szkolny - do celów edukacyjnych.

## 👤 Autor

Projekt szkolny - Wzorce Projektowe
