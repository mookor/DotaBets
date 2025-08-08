from abc import ABC, abstractmethod
from ML.dataloader import BaseDataLoader
from ML.dataloader.sql_loader import SQLReader
import pickle

class BaseModel(ABC):
    def __init__(self) -> None:
        self.model = None
        self.dataloader: BaseDataLoader = None
        self.df = None
        self._init_model()
        self._init_dataloader()

    def load_df(self, df):
        self.df = df

    @abstractmethod
    def _init_model(self):
        raise NotImplementedError

    def _init_dataloader(self):
        loader = SQLReader()
        self.df = loader.get_data()

    def _evaluate(self, X, y):
        test_score = self.model.score(X, y)
        return test_score

    def predict(self, X):
        return self.model.predict(X)

    def train(self):
        if self.dataloader is None:
            raise ValueError("Dataloader is None")

        X_train, X_test, y_train, y_test = self.dataloader.train_data()
        self.model.fit(X_train, y_train)
        test_score = self._evaluate(X_test, y_test)
        print(f"test_score after evaluate: {test_score}")
        train_score = self._evaluate(X_train, y_train)
        print(f"train_score after evaluate: {train_score}")
        return test_score, train_score

    def save_model(self, filepath: str):
        with open(filepath, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"Модель сохранена в {filepath}")

    def load_model(self, filepath: str):
        with open(filepath, 'rb') as f:
            self.model = pickle.load(f)
        print(f"Модель загружена из {filepath}")


    def predict_proba(self, X):
        return self.model.predict_proba(X) 