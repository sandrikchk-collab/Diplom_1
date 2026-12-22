# Diplom_1 — юнит-тесты Stellar Burgers

Юнит-тесты программы, которая помогает собрать бургер. Основной класс — `Burger`: булочка и ингредиенты в его тестах заменены моками.

## Структура
- `praktikum/` — код программы
- `tests/` — тесты, по файлу на каждый модуль
  - `test_burger.py` — класс `Burger` (моки и параметризация)
  - `test_bun.py`, `test_ingredient.py`, `test_database.py`, `test_praktikum.py` — остальные модули
  - `conftest.py` — фикстуры с моками
- `data.py` — тестовые данные
- `htmlcov/` — отчёт о покрытии (100%), открыть `htmlcov/index.html`

## Запуск
```bash
pip install -r requirements.txt
pytest --cov=praktikum --cov-report=term-missing --cov-report=html
```
