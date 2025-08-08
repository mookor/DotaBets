from ML.models.base import BaseModel
from ML.models.utils import create_random_forest_model, tune_random_forest_hyperparameters
from ML.dataloader import OnlyTeamBinaryDataLoader, OnlyHeroesBinaryDataLoader, THPBinaryDataLoader

class OnlyTeamBinaryRFModel(BaseModel):
    def __init__(self, n_estimators: int = 500, max_depth=None, random_state: int = 42, load = False):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self.load = load
        super().__init__()

    def _init_model(self):
        """Initialize the Random Forest classifier for binary classification"""
        self.model = create_random_forest_model(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            random_state=self.random_state
        )

    def tune_hyperparameters(self, n_iter=15, cv=5, scoring='roc_auc', n_jobs=-1):
        X_train, _, y_train, _ = self.dataloader.train_data()  
        
        best_estimator, best_params = tune_random_forest_hyperparameters(
            self.model, X_train, y_train, n_iter, cv, scoring, n_jobs, self.random_state
        )
        
        self.model = best_estimator
        
        return best_params

    def _init_dataloader(self):
        super()._init_dataloader()
        self.dataloader = OnlyTeamBinaryDataLoader(self.df, self.load)

class OnlyHeroesBinaryRFModel(OnlyTeamBinaryRFModel):
    def _init_dataloader(self):
        super()._init_dataloader()
        self.dataloader = OnlyHeroesBinaryDataLoader(self.df, self.load)

class THPBinaryRFModel(OnlyTeamBinaryRFModel):
    def _init_dataloader(self):
        super()._init_dataloader()
        self.dataloader = THPBinaryDataLoader(self.df, self.load) 