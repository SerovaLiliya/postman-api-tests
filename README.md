# API Automation Tests

Учебный проект по автоматизированному тестированию REST API на Python.

Проект демонстрирует навыки работы с HTTP-запросами, проверки ответов API, написания автотестов с помощью pytest и настройки автоматического запуска тестов через GitHub Actions.

[![API Tests](https://github.com/SerovaLiliya/postman-api-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/SerovaLiliya/postman-api-tests/actions/workflows/tests.yml)

## Технологии

- **Python 3.12** — язык программирования.
- **pytest** — фреймворк для написания и запуска автотестов.
- **requests** — библиотека для отправки HTTP-запросов.
- **JSON** — формат обмена данными.
- **Git и GitHub** — контроль версий и хранение проекта.
- **GitHub Actions** — автоматический запуск тестов при изменении кода.

## Тестируемый API

[JSONPlaceholder](https://jsonplaceholder.typicode.com/) — тестовый REST API, используемый для практики.

## Структура проекта

```text
postman-api-tests/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   └── test_api.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Реализованные тесты

В проекте реализовано 13 тестовых функций, которые формируют 15 тестовых случаев с учётом параметризации.

### 1. Проверка HTTP-методов

- `test_get_post` — получение существующей записи. Проверка статуса 200 и содержимого JSON.
- `test_create_post` — создание записи методом POST. Проверка статуса 201 и переданных данных.
- `test_update_post` — полное обновление записи методом PUT.
- `test_patch_post` — частичное обновление записи методом PATCH.
- `test_delete_post` — отправка запроса на удаление записи методом DELETE.

### 2. Негативные проверки

- `test_get_nonexistent_post` — проверка ответа 404 для несуществующих записей. Используется параметризация pytest.
- `test_get_post_with_invalid_id` — проверка запроса с некорректным идентификатором.
- `test_nonexistent_post_has_empty_response` — проверка пустого JSON-ответа для отсутствующей записи.
- `test_connection_error_handling` — проверка обработки ошибки соединения с помощью mock и monkeypatch.

### 3. Проверка данных и HTTP-ответов

- `test_post_data_types` — проверка типов данных JSON.
- `test_response_headers` — проверка заголовка Content-Type.
- `test_response_time` — измерение времени ответа API.
- `test_post_fields_are_not_blank` — проверка, что обязательные текстовые поля не пустые.

## Автоматизация тестирования

Для автоматического запуска используется GitHub Actions.

Workflow настроен на запуск при:
- отправке изменений в ветку main (push);
- создании Pull Request в ветку main.

В процессе выполнения GitHub Actions:
1. Загружает код репозитория.
2. Устанавливает Python 3.12.
3. Устанавливает зависимости из requirements.txt.
4. Запускает pytest.
5. Показывает результат выполнения тестов.

## Запуск проекта локально

Клонировать репозиторий:

```bash
git clone https://github.com/SerovaLiliya/postman-api-tests.git
cd postman-api-tests
```

Создать виртуальное окружение:

```bash
python3 -m venv venv
```

Активировать окружение:

```bash
source venv/bin/activate
```

Установить зависимости:

```bash
python -m pip install -r requirements.txt
```

Запустить тесты:

```bash
pytest -v
```

## Результат

- 15 успешно проходящих тестовых сценариев с учётом параметризации.
- Проверены основные HTTP-методы CRUD.
- Реализованы позитивные и негативные проверки.
- Настроен автоматический запуск тестов через GitHub Actions.

## Важные особенности тестового API

JSONPlaceholder является учебным API. Операции POST, PUT, PATCH и DELETE имитируют создание, обновление и удаление записей, но не сохраняют изменения в постоянном хранилище.

Тест обработки ошибки соединения использует mock, поэтому не требует реального отключения интернета.

Тест времени ответа измеряет длительность HTTP-запроса, но пока не устанавливает верхний порог допустимого времени.

## Автор проекта

Учебный проект для развития навыков QA Automation и практики автоматизированного тестирования REST API на Python.