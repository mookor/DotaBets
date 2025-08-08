from abc import ABC, abstractmethod
from sklearn.model_selection import train_test_split
import numpy as np

class BaseDataLoader(ABC):
    def __init__(self, df):
        self.df = df

    @abstractmethod
    def _get_features(self):
        raise NotImplementedError
    
    @abstractmethod
    def _get_targets(self):
        raise NotImplementedError

    def _cols(self):
        return self._get_features(), self._get_targets()

    def _get_feature_subset(self):
        feature_cols, target_cols = self._cols()
        return self.df[feature_cols], self.df[target_cols]

    def preprocess_input(self, data, is_train = False):
        return data
    
    def _preprocess_output(self, data):
        return data

    def train_data(self, test_size: float = 0.02, random_state = 42, is_train = True):
        X, y = self._get_feature_subset()
        X = self.preprocess_input(X, is_train = is_train)
        y = self._preprocess_output(y)

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
        return X_train.values, X_test.values, y_train.values, y_test.values 