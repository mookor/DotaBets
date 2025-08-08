
from ML.models.calculate_combinations import calculate_ensemble_prediction
def get_ensemble_prediction(predictions_dict):

    optimal_weights = [0.9592964391169042, 0.0005268713076792351, 0.04017668957541648]
    return calculate_ensemble_prediction(predictions_dict, optimal_weights)
