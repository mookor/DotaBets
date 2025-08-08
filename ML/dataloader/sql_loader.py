import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from typing import List, Dict, Tuple, Optional
import logging

class SQLReader:
    def __init__(self, db_path: str = "teams.db", batch_size: int = 10000):
        # Для SQLite используем простое подключение
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}')
        self.batch_size = batch_size
        self.data = None
        self.load_data_chunked()
    
    def load_data_chunked(self, query: str = None, chunk_size: int = 50000, table_name: str = "matches") -> pd.DataFrame:
        """Загрузка данных частями для больших таблиц"""
        if query is None:
            query = f"SELECT * FROM {table_name} ORDER BY match_id"
        
        chunks = []
        try:
            for chunk in pd.read_sql(query, self.engine, chunksize=chunk_size):
                chunks.append(chunk)
                logging.info(f"Загружен чанк размером {len(chunk)}")
            
            self.data = pd.concat(chunks, ignore_index=True)
            logging.info(f"Общий размер данных: {len(self.data)}")
            return self.data
            
        except Exception as e:
            logging.error(f"Ошибка загрузки данных: {e}")
            raise
        
    def get_data(self):
        return self.data



# Пример использования
if __name__ == "__main__":
    # Инициализация для SQLite
    loader = SQLReader()
    print(loader.get_data())