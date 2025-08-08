# Модуль базы данных DotaBets

Рефакторенный модуль для работы с базой данных команд и матчей Dota 2.

## Структура модуля

```
db/
├── __init__.py          # Основные экспорты
├── models.py            # Модели данных (Team, Match)
├── base.py              # Базовый менеджер подключений
├── repositories.py      # Репозитории для работы с данными
├── database.py          # Основной класс базы данных
├── examples.py          # Примеры использования
├── README.md           # Документация
└── db.py               # Устаревший файл (для обратной совместимости)
```

## Основные компоненты

### TeamsDatabase
Основной класс для работы с базой данных. Предоставляет удобный интерфейс для всех операций.

### Модели данных
- **Team**: Модель команды с полями team_id, name, rating, wins, losses, last_match_time
- **Match**: Модель матча с полями match_id, team_1_id, team_2_id, duration, heroes, players и др.

### Репозитории
- **TeamRepository**: Репозиторий для работы с командами
- **MatchRepository**: Репозиторий для работы с матчами

## Быстрый старт

```python
from db import TeamsDatabase

# Создание экземпляра базы данных
db = TeamsDatabase("teams.db")

# Добавление команды
team_data = {
    'team_id': 1,
    'name': 'Team Liquid',
    'rating': 1500.0,
    'wins': 10,
    'losses': 5,
    'last_match_time': 1640995200
}
team = db.add_team(team_data)

# Добавление матча
match_data = {
    'match_id': 1,
    'team_1_id': 1,
    'team_2_id': 2,
    'team_1_name': 'Team Liquid',
    'team_2_name': 'OG',
    'team_1_win': True,
    'team_2_win': False,
    'duration': 3600,
    'start_time': 1640995200,
    'end_time': 1640998800,
    'patch': 7.35
}
match = db.add_match(match_data)

# Закрытие соединения
db.close()
```

## Использование контекстного менеджера

```python
with TeamsDatabase("teams.db") as db:
    teams = db.get_all_teams()
    matches = db.get_recent_matches(10)
    # Соединение автоматически закроется
```

## Основные методы

### Работа с командами
- `add_team(team_data)` - Добавление команды
- `get_team_by_id(team_id)` - Получение команды по ID
- `get_team_by_name(name)` - Получение команды по названию
- `get_all_teams()` - Получение всех команд
- `update_team(team_id, update_data)` - Обновление команды
- `delete_team(team_id)` - Удаление команды
- `upsert_team(team_data)` - Добавление или обновление команды
- `bulk_upsert_teams(teams_data)` - Массовое добавление/обновление команд
- `get_top_teams(limit)` - Получение топ команд
- `search_teams_by_name(search_term)` - Поиск команд по названию

### Работа с матчами
- `add_match(match_data)` - Добавление матча
- `get_match_by_id(match_id)` - Получение матча по ID
- `get_all_matches()` - Получение всех матчей
- `get_matches_by_team(team_id)` - Получение матчей команды
- `get_matches_between_teams(team_1_id, team_2_id)` - Матчи между командами
- `get_recent_matches(limit)` - Последние матчи
- `get_matches_by_date_range(start_timestamp, end_timestamp)` - Матчи по датам
- `update_match(match_id, update_data)` - Обновление матча
- `delete_match(match_id)` - Удаление матча
- `upsert_match(match_data)` - Добавление или обновление матча
- `bulk_upsert_matches(matches_data)` - Массовое добавление/обновление матчей

## Преимущества рефакторинга

### 1. Разделение ответственности
- **Модели** (`models.py`) - только структура данных
- **Репозитории** (`repositories.py`) - логика доступа к данным
- **База данных** (`database.py`) - высокоуровневый интерфейс

### 2. Улучшенная обработка ошибок
- Автоматическое управление сессиями через контекстные менеджеры
- Логирование операций
- Правильная обработка транзакций

### 3. Типизация
- Полная типизация всех методов
- Улучшенная поддержка IDE
- Лучшая документация кода

### 4. Расширяемость
- Легко добавлять новые репозитории
- Простое тестирование компонентов
- Возможность замены реализации

### 5. Обратная совместимость
- Старый файл `db.py` остается работоспособным
- Предупреждения о устаревшем API
- Плавная миграция

## Миграция с старого API

### Старый код:
```python
from db.db import TeamsDatabase

db = TeamsDatabase("teams.db")
team = db.add_team(team_data)
db.close()
```

### Новый код:
```python
from db import TeamsDatabase

# Вариант 1: Явное закрытие
db = TeamsDatabase("teams.db")
team = db.add_team(team_data)
db.close()

# Вариант 2: Контекстный менеджер (рекомендуется)
with TeamsDatabase("teams.db") as db:
    team = db.add_team(team_data)
```

## Примеры использования

Смотрите файл `examples.py` для подробных примеров использования всех возможностей модуля.

## Логирование

Модуль использует стандартное логирование Python. Для включения логов:

```python
import logging
logging.basicConfig(level=logging.INFO)
```

## Тестирование

Для тестирования можно использовать временную базу данных:

```python
import tempfile
import os

with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
    db_path = tmp.name

try:
    with TeamsDatabase(db_path) as db:
        # Тестовые операции
        pass
finally:
    os.unlink(db_path)  # Удаляем временный файл
``` 