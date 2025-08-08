from ML.models.ensemble_utils import get_ensemble_prediction
from ML.models.calculate_combinations import init_models_list
from teams import teams_dict
from players import players_dict
from heroes import heroes_dict
import pandas as pd
def predict_ensemble(models_list, input_data):
    predictions_dict = {}
    for model_name, model_class, model_path in models_list:
        model = model_class(load = True)
        model.load_model(model_path)
        X_test = model.dataloader.preprocess_input(input_data, is_train = False)
        predictions = model.predict_proba(X_test)
        predictions_dict[model_name] = predictions
    return get_ensemble_prediction(predictions_dict)



radiant_players_names = []
for i in range(5):
    name = input(f"Введите имя игрока {i+1}: ")
    player_id = players_dict[name]
    radiant_players_names.append(player_id)

dire_players_names = []
for i in range(5):
    name = input(f"Введите имя игрока {i+1}: ")
    player_id = players_dict[name]
    dire_players_names.append(player_id)

radiant_heroes_names = []
for i in range(5):
    name = input(f"Введите имя героя {i+1}: ")
    hero_id = heroes_dict[name]
    radiant_heroes_names.append(hero_id)

dire_heroes_names = []
for i in range(5):
    name = input(f"Введите имя героя {i+1}: ")
    hero_id = heroes_dict[name]
    dire_heroes_names.append(hero_id)

team_1_name = input("Введите название первой команды: ")
team_1_id = teams_dict[team_1_name]

team_2_name = input("Введите название второй команды: ")
# team_2_name = 'HYDRA'
team_2_id = teams_dict[team_2_name]



df = pd.DataFrame(columns=['team_1_id', 'team_2_id', 
                           'radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5', 
                           'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10', 
'patch', 'radiant_player_1', 'radiant_player_2', 'radiant_player_3', 'radiant_player_4', 'radiant_player_5', 'dire_player_6', 'dire_player_7', 'dire_player_8', 'dire_player_9', 'dire_player_10'])

# Разворачиваем списки героев и игроков
row_data = [
    team_1_id, team_2_id,  # team_1_id, team_2_id
    *radiant_heroes_names,  # radiant_hero_1, radiant_hero_2, radiant_hero_3, radiant_hero_4, radiant_hero_5
    *dire_heroes_names,     # dire_hero_6, dire_hero_7, dire_hero_8, dire_hero_9, dire_hero_10
    58,                   # patch
    *radiant_players_names, # radiant_player_1, radiant_player_2, radiant_player_3, radiant_player_4, radiant_player_5
    *dire_players_names     # dire_player_6, dire_player_7, dire_player_8, dire_player_9, dire_player_10
]

df.loc[len(df)] = row_data
print(df)

# Инициализируем модели
models_list = init_models_list()

# Выполняем предсказание
prediction = predict_ensemble(models_list, df)
print(f"\nПредсказание: {prediction}")