# API Automation Tests

Учебный проект по автоматизированному тестированию REST API на Python.

## Технологии

- Python 3.12
- pytest — запуск и организация автотестов
- requests — отправка HTTP-запросов
- JSON — формат обмена данными

## Тестируемый API

[JSONPlaceholder](https://jsonplaceholder.typicode.com/)

## Реализованные тесты

1. `test_get_post` — проверка получения существующей записи (GET, статус 200).
2. `test_get_nonexistent_post` — проверка запроса к несуществующей записи (GET, статус 404).
3. `test_create_post` — проверка создания записи (POST, статус 201).
4. `test_post_data_types` — проверка типов данных в JSON-ответе.

## Запуск проекта

Установка зависимостей:

```bash
pip install requests pytest
```

Запуск тестов:

```bash
pytest -v
```

## Результат

Все 4 автоматизированных теста успешно пройдены.

Проект создан в учебных целях для практики API-тестирования на Python.