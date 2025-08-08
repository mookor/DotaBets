# Импорты для обратной совместимости
from .base import BaseDataLoader
from .loaders import OnlyTeamBinaryDataLoader, OnlyHeroesBinaryDataLoader, THPBinaryDataLoader
from .utils import save_encoder, load_encoder
from .sql_loader import SQLReader

# Тестовый код
if __name__ == "__main__":
    from sql_loader import SQLReader
    loader = SQLReader()
    df = loader.get_data()

    only_team_binary_dataloader = OnlyTeamBinaryDataLoader(df)
    x, x2, y, y2 = only_team_binary_dataloader.train_data()
    print("Тест завершен успешно!")