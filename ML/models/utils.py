from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV
import numpy as np


def create_random_forest_model(n_estimators: int = 500, max_depth=None, random_state: int = 42):
    """Создает Random Forest классификатор с заданными параметрами"""
    return RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
        class_weight='balanced'  
    )

def get_hyperparameter_distribution():
    """Возвращает распределение гиперпараметров для Random Forest"""
    return {
        'n_estimators': np.arange(100, 501, 100),  # 100, 200, ..., 500
        'max_depth': [None, 5, 10, 15, 20, 30],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4],
        'max_features': ['sqrt', 'log2', 0.5, 0.8],
        'bootstrap': [True, False],
        'class_weight': ['balanced']
    }

def tune_random_forest_hyperparameters(model, X_train, y_train, n_iter=15, cv=5, scoring='roc_auc', n_jobs=-1, random_state=42):
    """Выполняет настройку гиперпараметров для Random Forest модели"""
    param_dist = get_hyperparameter_distribution()

    # Initialize RandomizedSearchCV
    search = RandomizedSearchCV(
        estimator=RandomForestClassifier(class_weight='balanced', random_state=random_state),
        param_distributions=param_dist,
        n_iter=n_iter,
        cv=cv,
        scoring=scoring,
        n_jobs=n_jobs,
        random_state=random_state
    )

    # Fit the search
    search.fit(X_train, y_train.ravel())

    # Print best parameters and score
    print(f"Best parameters: {search.best_params_}")
    print(f"Best {scoring} score: {search.best_score_:.4f}")

    return search.best_estimator_, search.best_params_
