# Импорты для обратной совместимости
from ML.models import BaseModel
from ML.models import (
    OnlyTeamBinaryRFModel, OnlyHeroesBinaryRFModel, THPBinaryRFModel,
    OnlyTeamBinaryAutoMLModel, OnlyHeroesBinaryAutoMLModel, THPBinaryAutoMLModel,
    OnlyTeamBinaryFLAMLModel, OnlyTeamBinaryOptunaModel, OnlyTeamBinaryPyCaretModel
)

def compare_all_models(time_limit=1, n_trials=50):
    """
    Сравнение всех доступных моделей (RF и AutoML)
    
    Args:
        time_limit (int): Время обучения для AutoML моделей в секундах
        n_trials (int): Количество попыток для Optuna
    
    Returns:
        dict: Результаты всех моделей
    """
    results = {}
    
    # RF модели
    rf_models = [
        ("THPBinaryRFModel", THPBinaryRFModel),
        ("OnlyHeroesBinaryRFModel", OnlyHeroesBinaryRFModel),
        ("OnlyTeamBinaryRFModel", OnlyTeamBinaryRFModel)
    ]
    
    print("=== Тестирование Random Forest моделей ===")
    for name, model_class in rf_models:
        try:
            print(f"Тестирование {name}...")
            model = model_class()
            model.tune_hyperparameters()
            test_score, train_score = model.train()
            results[name] = {
                "test_score": test_score,
                "train_score": train_score,
                "overfitting": train_score - test_score,
                "type": "Random Forest"
            }
            print(f"{name}: test={test_score:.4f}, train={train_score:.4f}")
            
            # Сохранение модели
            try:
                model.save_model(f'ML/saved_models/{name}_COMPARISON.pkl')
                print(f"  Модель сохранена: ML/saved_models/{name}_COMPARISON.pkl")
            except Exception as save_error:
                print(f"  Ошибка сохранения {name}: {save_error}")
            
            del model
        except Exception as e:
            print(f"Ошибка с {name}: {e}")
            results[name] = None
    
    # AutoML модели
    # automl_models = [
    #     # ("OnlyTeamBinaryFLAMLModel", OnlyTeamBinaryFLAMLModel, {"time_limit": time_limit}),
    #     # ("OnlyTeamBinaryOptunaModel", OnlyTeamBinaryOptunaModel, {"n_trials": n_trials}),
    #     # ("OnlyTeamBinaryPyCaretModel", OnlyTeamBinaryPyCaretModel, {}),
    #     # ("THPBinaryAutoMLModel", THPBinaryAutoMLModel, {"automl_type": "flaml", "time_limit": time_limit}),
    #     # ("OnlyHeroesBinaryAutoMLModel", OnlyHeroesBinaryAutoMLModel, {"automl_type": "flaml", "time_limit": time_limit}),
    #     # ("OnlyTeamBinaryAutoMLModel", OnlyTeamBinaryAutoMLModel, {"automl_type": "flaml", "time_limit": time_limit})
    # ]
    
    # print("\n=== Тестирование AutoML моделей ===")
    # for name, model_class, params in automl_models:
    #     try:
    #         print(f"Тестирование {name}...")
    #         model = model_class(**params)
    #         test_score, train_score = model.train()
    #         results[name] = {
    #             "test_score": test_score,
    #             "train_score": train_score,
    #             "overfitting": train_score - test_score,
    #             "type": "AutoML"
    #         }
    #         print(f"{name}: test={test_score:.4f}, train={train_score:.4f}")
            
    #         # Сохранение модели
    #         try:
    #             model.save_model(f'ML/saved_models/{name}_COMPARISON.pkl')
    #             print(f"  Модель сохранена: ML/saved_models/{name}_COMPARISON.pkl")
    #         except Exception as save_error:
    #             print(f"  Ошибка сохранения {name}: {save_error}")
            
    #         del model
    #     except Exception as e:
    #         print(f"Ошибка с {name}: {e}")
    #         results[name] = None
    
    return results

def get_best_model(results):
    """
    Получение лучшей модели по результатам сравнения
    
    Args:
        results (dict): Результаты сравнения моделей
    
    Returns:
        tuple: (имя_модели, результаты)
    """
    valid_results = {k: v for k, v in results.items() if v is not None}
    if not valid_results:
        return None, None
    
    best_model = max(valid_results.items(), key=lambda x: x[1]["test_score"])
    return best_model

def print_comparison_summary(results):
    """
    Вывод сводки сравнения моделей
    
    Args:
        results (dict): Результаты сравнения моделей
    """
    print("\n" + "="*80)
    print("СВОДКА СРАВНЕНИЯ МОДЕЛЕЙ")
    print("="*80)
    
    # Разделение по типам
    rf_results = {k: v for k, v in results.items() if v and v["type"] == "Random Forest"}
    automl_results = {k: v for k, v in results.items() if v and v["type"] == "AutoML"}
    
    print(f"\nRandom Forest модели ({len(rf_results)}):")
    print("-" * 60)
    for name, result in rf_results.items():
        print(f"{name:25} | Test: {result['test_score']:.4f} | Train: {result['train_score']:.4f} | Overfitting: {result['overfitting']:.4f}")
    
    print(f"\nAutoML модели ({len(automl_results)}):")
    print("-" * 60)
    for name, result in automl_results.items():
        print(f"{name:25} | Test: {result['test_score']:.4f} | Train: {result['train_score']:.4f} | Overfitting: {result['overfitting']:.4f}")
    
    # Лучшие модели
    if rf_results:
        best_rf = max(rf_results.items(), key=lambda x: x[1]["test_score"])
        print(f"\nЛучшая RF модель: {best_rf[0]} (test_score: {best_rf[1]['test_score']:.4f})")
    
    if automl_results:
        best_automl = max(automl_results.items(), key=lambda x: x[1]["test_score"])
        print(f"Лучшая AutoML модель: {best_automl[0]} (test_score: {best_automl[1]['test_score']:.4f})")
    
    # Общий лучший
    best_overall = get_best_model(results)
    if best_overall[0]:
        print(f"\nЛУЧШАЯ МОДЕЛЬ ВООБЩЕ: {best_overall[0]} (test_score: {best_overall[1]['test_score']:.4f})")
    
    # Информация о сохраненных моделях
    print(f"\nСОХРАНЕННЫЕ МОДЕЛИ:")
    print("-" * 60)
    valid_models = {k: v for k, v in results.items() if v is not None}
    for name in valid_models.keys():
        print(f"  {name}: ML/saved_models/{name}_COMPARISON.pkl")
    
    print("="*80)

# Тестовый код
if __name__ == '__main__':
    print("=== ЗАПУСК ПОЛНОГО СРАВНЕНИЯ МОДЕЛЕЙ ===")
    
    # Запуск сравнения всех моделей
    results = compare_all_models(time_limit=300, n_trials=50)
    
    # Вывод сводки
    print_comparison_summary(results)
    
    # Сохранение лучшей модели
    best_model_name, best_model_results = get_best_model(results)
    best_model_name = None
    if best_model_name:
        print(f"\nСохранение лучшей модели: {best_model_name}")
        try:
            # Определяем класс модели по имени
            model_classes = {
                "THPBinaryRFModel": THPBinaryRFModel,
                "OnlyHeroesBinaryRFModel": OnlyHeroesBinaryRFModel,
                "OnlyTeamBinaryRFModel": OnlyTeamBinaryRFModel,
                "OnlyTeamBinaryFLAMLModel": OnlyTeamBinaryFLAMLModel,
                "OnlyTeamBinaryOptunaModel": OnlyTeamBinaryOptunaModel,
                "OnlyTeamBinaryPyCaretModel": OnlyTeamBinaryPyCaretModel,
                "THPBinaryAutoMLModel": THPBinaryAutoMLModel,
                "OnlyHeroesBinaryAutoMLModel": OnlyHeroesBinaryAutoMLModel,
                "OnlyTeamBinaryAutoMLModel": OnlyTeamBinaryAutoMLModel
            }
            
            if best_model_name in model_classes:
                model_class = model_classes[best_model_name]
                
                # Параметры для AutoML моделей
                if "FLAML" in best_model_name:
                    model = model_class(time_limit=300)
                elif "Optuna" in best_model_name:
                    model = model_class(n_trials=50)
                elif "AutoML" in best_model_name and "FLAML" not in best_model_name:
                    model = model_class(automl_type='flaml', time_limit=300)
                else:
                    model = model_class()
                    if hasattr(model, 'tune_hyperparameters'):
                        model.tune_hyperparameters()
                
                # Обучение и сохранение
                model.train()
                model.save_model(f'ML/saved_models/{best_model_name}_BEST.pkl')
                print(f"Лучшая модель сохранена как: ML/saved_models/{best_model_name}_BEST.pkl")
                
        except Exception as e:
            print(f"Ошибка при сохранении лучшей модели: {e}")
    
    print("\n=== ТЕСТ ЗАВЕРШЕН ===")
    
    