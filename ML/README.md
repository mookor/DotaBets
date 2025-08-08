# ML Модуль для DotaBets

Полностью переработанный модуль машинного обучения для предсказания результатов матчей Dota 2.

## 🚀 Основные возможности

- **Модульная архитектура** - четкое разделение ответственности
- **Типизация** - полная поддержка type hints
- **Конфигурируемость** - гибкая система настроек
- **Интеграция с новым DB модулем** - использование рефакторенной базы данных
- **Фабрики** - удобное создание моделей и пайплайнов
- **Логирование** - подробное логирование всех операций
- **Обработка ошибок** - специализированные исключения

## 📁 Структура модуля

```
ML/
├── core/                   # Базовые интерфейсы и конфигурация
│   ├── __init__.py
│   ├── config.py          # Конфигурация системы
│   ├── exceptions.py      # Специализированные исключения
│   └── interfaces.py      # Базовые интерфейсы
├── data/                  # Загрузка и обработка данных
│   ├── __init__.py
│   ├── loaders.py         # Загрузчики данных
│   ├── processors.py      # Обработка данных
│   └── splitters.py       # Разделение данных
├── features/              # Инженерия признаков
│   ├── __init__.py
│   ├── engineers.py       # Инженеры признаков
│   └── utils.py          # Утилиты для работы с признаками
├── models/                # Модели машинного обучения
│   ├── __init__.py
│   ├── base.py           # Базовый класс моделей
│   ├── classifiers.py    # Классификаторы
│   ├── regressors.py     # Регрессоры
│   └── factory.py        # Фабрика моделей
├── pipelines/             # ML пайплайны
│   ├── __init__.py
│   ├── base.py           # Базовый класс пайплайнов
│   ├── training.py       # Пайплайн обучения
│   ├── prediction.py     # Пайплайн предсказаний
│   └── factory.py        # Фабрика пайплайнов
├── examples/              # Примеры использования
│   └── basic_usage.py    # Базовый пример
├── __init__.py           # Основной файл модуля
└── README.md             # Документация
```

## 🛠 Установка и настройка

### Требования

```bash
pip install pandas numpy scikit-learn
pip install xgboost lightgbm  # опционально
```

### Базовая настройка

```python
from ML import MLConfig

# Создание конфигурации по умолчанию
config = MLConfig()

# Настройка параметров
config.data.db_path = "path/to/your/database.db"
config.model.n_estimators = 1000
config.training.cv_folds = 5
```

## 📖 Быстрый старт

### 1. Загрузка данных

```python
from ML import DatabaseLoader, MLConfig

config = MLConfig()
loader = DatabaseLoader(config.data)
data = loader.load_data()
print(f"Загружено {len(data)} записей")
```

### 2. Инженерия признаков

```python
from ML import TeamFeatureEngineer

# Создание и обучение инженера признаков
feature_engineer = TeamFeatureEngineer()
X_train_features = feature_engineer.fit_transform(X_train)
X_test_features = feature_engineer.transform(X_test)
```

### 3. Создание и обучение модели

```python
from ML import RandomForestClassifier, ModelFactory

# Способ 1: Прямое создание
model = RandomForestClassifier(config.model, config.training)
model.fit(X_train_features, y_train)

# Способ 2: Через фабрику
model = ModelFactory.create_model('random_forest_classifier')
model.fit(X_train_features, y_train)
```

### 4. Оценка и предсказания

```python
# Оценка качества
train_score = model.score(X_train_features, y_train)
test_score = model.score(X_test_features, y_test)

# Предсказания
predictions = model.predict(X_test_features)
probabilities = model.predict_proba(X_test_features)

# Важность признаков
feature_importance = model.get_feature_importance()
```

### 5. Сохранение и загрузка

```python
# Сохранение
model.save("models/my_model.pkl")

# Загрузка
loaded_model = RandomForestClassifier.load("models/my_model.pkl")
```

## 🔧 Доступные модели

### Классификаторы
- `RandomForestClassifier` - Random Forest
- `XGBoostClassifier` - XGBoost
- `LightGBMClassifier` - LightGBM
- `GradientBoostingClassifier` - Gradient Boosting
- `LogisticRegressionClassifier` - Logistic Regression
- `MLPClassifier` - Multi-layer Perceptron

### Регрессоры
- `RandomForestRegressor` - Random Forest
- `XGBoostRegressor` - XGBoost
- `LightGBMRegressor` - LightGBM
- `GradientBoostingRegressor` - Gradient Boosting
- `RidgeRegressor` - Ridge Regression
- `MLPRegressor` - Multi-layer Perceptron

## 🏗 Инженеры признаков

### TeamFeatureEngineer
Создает признаки на основе ID команд и патча.

**Входные колонки:**
- `team_1_id`, `team_2_id`, `patch`

**Выходные признаки:**
- `team_1_id_encoded`, `team_2_id_encoded`, `patch`

### HeroesFeatureEngineer
Создает признаки на основе комбинаций героев.

**Входные колонки:**
- `radiant_hero_1` - `radiant_hero_5`
- `dire_hero_6` - `dire_hero_10`
- `patch`

**Выходные признаки:**
- `radiant_heroes_encoded`, `dire_heroes_encoded`, `patch`

### TeamHeroesPlayersFeatureEngineer
Создает признаки на основе команд, героев и игроков.

**Входные колонки:**
- Все колонки героев и игроков
- `patch`

**Выходные признаки:**
- `radiant_heroes_encoded`, `dire_heroes_encoded`
- `radiant_players_encoded`, `dire_players_encoded`
- `patch`

## ⚙️ Конфигурация

### DataConfig
```python
@dataclass
class DataConfig:
    db_path: str = "teams.db"
    batch_size: int = 10000
    chunk_size: int = 50000
    test_size: float = 0.2
    random_state: int = 42
```

### ModelConfig
```python
@dataclass
class ModelConfig:
    n_estimators: int = 500
    max_depth: Optional[int] = None
    random_state: int = 42
    class_weight: str = 'balanced'
    n_jobs: int = -1
```

### TrainingConfig
```python
@dataclass
class TrainingConfig:
    cv_folds: int = 5
    n_iter: int = 15
    scoring: str = 'roc_auc'
    save_models: bool = True
    save_encoders: bool = True
```

## 🔍 Логирование

Модуль использует стандартное логирование Python:

```python
import logging

# Настройка уровня логирования
logging.basicConfig(level=logging.INFO)

# Логи будут показывать:
# - Загрузку данных
# - Обучение моделей
# - Сохранение/загрузку
# - Ошибки и предупреждения
```

## 🚨 Обработка ошибок

Модуль предоставляет специализированные исключения:

```python
from ML import (
    MLException,
    DataLoaderException,
    ModelException,
    FeatureEngineeringException
)

try:
    # Ваш код
    pass
except DataLoaderException as e:
    print(f"Ошибка загрузки данных: {e}")
except ModelException as e:
    print(f"Ошибка модели: {e}")
except FeatureEngineeringException as e:
    print(f"Ошибка инженерии признаков: {e}")
```

## 📊 Примеры использования

Смотрите файл `examples/basic_usage.py` для полного примера использования модуля.

## 🔄 Миграция со старого кода

### Старый код:
```python
from ML.dataloader.dataloader import OnlyTeamBinaryDataLoader
from ML.models.models import OnlyTeamBinaryRFModel

dataloader = OnlyTeamBinaryDataLoader(df)
X_train, X_test, y_train, y_test = dataloader.train_data()

model = OnlyTeamBinaryRFModel()
model.train()
```

### Новый код:
```python
from ML import (
    DatabaseLoader, TeamFeatureEngineer, 
    RandomForestClassifier, DataSplitter, MLConfig
)

config = MLConfig()
loader = DatabaseLoader(config.data)
data = loader.load_data()

splitter = DataSplitter(config.data)
X_train, X_test, y_train, y_test = splitter.split_dataframe(data, 'team_1_win')

feature_engineer = TeamFeatureEngineer()
X_train_features = feature_engineer.fit_transform(X_train)
X_test_features = feature_engineer.transform(X_test)

model = RandomForestClassifier(config.model, config.training)
model.fit(X_train_features, y_train)
```

## 🤝 Вклад в разработку

1. Следуйте принципам SOLID
2. Добавляйте типизацию для всех функций
3. Пишите тесты для новых компонентов
4. Обновляйте документацию
5. Используйте логирование для отладки

## 📝 Лицензия

Этот модуль является частью проекта DotaBets. 