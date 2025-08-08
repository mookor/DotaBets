
from ML.models.calculate_combinations import calculate_ensemble_prediction
def get_ensemble_prediction(predictions_dict):

    optimal_weights = [0.9596220087833379, 3.447203119113792e-05, 0.0403435191854709]
    return calculate_ensemble_prediction(predictions_dict, optimal_weights)
