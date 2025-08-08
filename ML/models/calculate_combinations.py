import numpy as np
from sklearn.metrics import roc_auc_score, accuracy_score, log_loss
import optuna

from ML.models import (
    OnlyTeamBinaryRFModel, OnlyHeroesBinaryRFModel, THPBinaryRFModel,
)


def calculate_ensemble_prediction(predictions_dict, weights):
    """
    Вычисляет взвешенное предсказание ансамбля
    """
    ensemble_pred = np.zeros_like(list(predictions_dict.values())[0])
    for i, (model_name, pred) in enumerate(predictions_dict.items()):
        ensemble_pred += weights[i] * pred
    return ensemble_pred


def objective_function(trial, predictions_dict, y_true, metric='roc_auc'):
    """
    Целевая функция для Optuna
    """
    n_models = len(predictions_dict)
    
    # Генерируем веса с помощью Optuna
    weights = []
    for i in range(n_models):
        weights.append(trial.suggest_float(f'weight_{i}', 0.0, 1.0))
    
    # Нормализуем веса
    weights = np.array(weights)
    weights = weights / np.sum(weights)
    
    ensemble_pred = calculate_ensemble_prediction(predictions_dict, weights)
    
    if metric == 'roc_auc':
        score = roc_auc_score(y_true, ensemble_pred[:, 1])
        return -score  # Минимизируем отрицательный ROC-AUC
    elif metric == 'accuracy':
        score = accuracy_score(y_true, ensemble_pred[:, 1] > 0.5)
        return -score  # Минимизируем отрицательный accuracy
    elif metric == 'log_loss':
        return log_loss(y_true, ensemble_pred)
    else:
        raise ValueError(f"Unknown metric: {metric}")


def find_optimal_weights(predictions_dict, y_true, metric='roc_auc', n_trials=1000):
    """
    Находит оптимальные веса для ансамбля с помощью Optuna
    """
    study = optuna.create_study(direction='minimize')
    
    objective = lambda trial: objective_function(trial, predictions_dict, y_true, metric)
    study.optimize(objective, n_trials=n_trials)
    
    # Получаем лучшие веса
    best_params = study.best_params
    weights = np.array([best_params[f'weight_{i}'] for i in range(len(predictions_dict))])
    
    # Нормализуем веса
    weights = weights / np.sum(weights)
    
    return weights, study.best_value


def evaluate_ensemble(predictions_dict, y_true, weights=None):
    """
    Оценивает качество ансамбля
    """
    if weights is None:
        weights = np.ones(len(predictions_dict)) / len(predictions_dict)
    
    ensemble_pred = calculate_ensemble_prediction(predictions_dict, weights)
    
    results = {
        'roc_auc': roc_auc_score(y_true, ensemble_pred[:, 1]),
        'accuracy': accuracy_score(y_true, ensemble_pred[:, 1] > 0.5),
        'log_loss': log_loss(y_true, ensemble_pred)
    }
    
    return results, ensemble_pred
def init_models_list():
    models_list = [
        ("THPBinaryRFModel", THPBinaryRFModel, "ML/saved_models/THPBinaryRFModel_COMPARISON.pkl"),
        ("OnlyHeroesBinaryRFModel", OnlyHeroesBinaryRFModel, "ML/saved_models/OnlyHeroesBinaryRFModel_COMPARISON.pkl"),
        ("OnlyTeamBinaryRFModel", OnlyTeamBinaryRFModel, "ML/saved_models/OnlyTeamBinaryRFModel_COMPARISON.pkl"),
    ]
    return models_list

if __name__ == "__main__":
    models = init_models_list()
    
    print("Загрузка моделей...")
    predictions_dict = {}
    y_true = None
    
    for model_name, model_class, model_path in models:
        print(f"Загружаем {model_name}...")
        model = model_class(load = True)
        model.load_model(model_path)
        X_train, X_test, y_train, y_test = model.dataloader.train_data(is_train = False)
        
        predictions = model.predict_proba(X_train)
        predictions_dict[model_name] = predictions
        y_true = y_train
    
    print(f"Загружено {len(models)} моделей")
    
    # Проверим, что модели дают разные предсказания
    print("\nПроверка разнообразия предсказаний:")
    predictions_list = list(predictions_dict.values())
    for i in range(len(predictions_list)):
        for j in range(i+1, len(predictions_list)):
            diff = np.mean(np.abs(predictions_list[i] - predictions_list[j]))
            print(f"  Разница между моделями {i} и {j}: {diff:.4f}")
    
    # Оценка индивидуальных моделей
    print("\nКачество отдельных моделей:")
    for model_name, pred in predictions_dict.items():
        score = roc_auc_score(y_true, pred[:, 1])
        print(f"  {model_name}: ROC-AUC = {score:.4f}")
    
    # Простой ансамбль (равные веса)
    print("\nПростой ансамбль (равные веса):")
    equal_weights = np.ones(len(models)) / len(models)
    equal_results, _ = evaluate_ensemble(predictions_dict, y_true, equal_weights)
    print(f"  ROC-AUC: {equal_results['roc_auc']:.4f}")
    print(f"  Accuracy: {equal_results['accuracy']:.4f}")
    
    # Оптимизация весов по ROC-AUC с помощью Optuna
    print("\nОптимизация весов по ROC-AUC (Optuna):")
    optimal_weights_roc, optimal_score_roc = find_optimal_weights(
        predictions_dict, y_true, metric='roc_auc', n_trials=200
    )
    
    print("Оптимальные веса:")
    for i, model_name in enumerate(predictions_dict.keys()):
        print(f"  {model_name}: {optimal_weights_roc[i]:.4f}")
    
    print(f"Лучший score: {-optimal_score_roc:.4f}")
    
    optimal_results_roc, _ = evaluate_ensemble(predictions_dict, y_true, optimal_weights_roc)
    print(f"ROC-AUC: {optimal_results_roc['roc_auc']:.4f}")
    print(f"Accuracy: {optimal_results_roc['accuracy']:.4f}")
    
    # Проверим, действительно ли веса разные
    if np.allclose(optimal_weights_roc, np.ones(len(models)) / len(models), atol=1e-6):
        print("ВНИМАНИЕ: Получены равные веса, возможно модели слишком похожи!")
    
    # Оптимизация весов по accuracy с помощью Optuna
    print("\nОптимизация весов по accuracy (Optuna):")
    optimal_weights_acc, optimal_score_acc = find_optimal_weights(
        predictions_dict, y_true, metric='accuracy', n_trials=200
    )
    
    print("Оптимальные веса:")
    for i, model_name in enumerate(predictions_dict.keys()):
        print(f"  {model_name}: {optimal_weights_acc[i]:.4f}")
    
    print(f"Лучший score: {-optimal_score_acc:.4f}")
    
    optimal_results_acc, _ = evaluate_ensemble(predictions_dict, y_true, optimal_weights_acc)
    print(f"ROC-AUC: {optimal_results_acc['roc_auc']:.4f}")
    print(f"Accuracy: {optimal_results_acc['accuracy']:.4f}")
    
    # Сравнение методов
    print("\nСравнение методов:")
    print(f"{'Метод':<25} {'ROC-AUC':<10} {'Accuracy':<10}")
    print("-" * 45)
    print(f"{'Лучшая модель':<25} {max([roc_auc_score(y_true, pred[:, 1]) for pred in predictions_dict.values()]):<10.4f} {max([accuracy_score(y_true, pred[:, 1] > 0.5) for pred in predictions_dict.values()]):<10.4f}")
    print(f"{'Равные веса':<25} {equal_results['roc_auc']:<10.4f} {equal_results['accuracy']:<10.4f}")
    print(f"{'Optuna ROC-AUC':<25} {optimal_results_roc['roc_auc']:<10.4f} {optimal_results_roc['accuracy']:<10.4f}")
    print(f"{'Optuna Accuracy':<25} {optimal_results_acc['roc_auc']:<10.4f} {optimal_results_acc['accuracy']:<10.4f}")
    
    # Сохранение результатов
    import json
    results = {
        'equal_weights': equal_weights.tolist(),
        'optimal_weights_roc': optimal_weights_roc.tolist(),
        'optimal_weights_acc': optimal_weights_acc.tolist(),
        'test_results': {
            'equal': equal_results,
            'optimal_roc': optimal_results_roc,
            'optimal_acc': optimal_results_acc
        }
    }
    
    with open('ML/saved_models/ensemble_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("\nРезультаты сохранены в ML/saved_models/ensemble_results.json")
    
    # Создаем функцию для использования ансамбля
    ensemble_function_code = f"""
from ML.models.calculate_combinations import calculate_ensemble_prediction
def get_ensemble_prediction(predictions_dict):

    optimal_weights = {optimal_weights_roc.tolist()}
    return calculate_ensemble_prediction(predictions_dict, optimal_weights)
"""
    
    with open('ML/models/ensemble_utils.py', 'w') as f:
        f.write(ensemble_function_code)
    
    print("Утилита для ансамбля сохранена в ML/models/ensemble_utils.py") 





