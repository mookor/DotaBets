from sklearn.preprocessing import LabelEncoder
import numpy as np
from .base import BaseDataLoader
from .utils import save_encoder, load_encoder

class OnlyTeamBinaryDataLoader(BaseDataLoader):
    def __init__(self, df, load = False, encoder_path = 'ML/encoders/OnlyTeamBinaryDataLoader_encoder.pkl'):
        super().__init__(df)
        self.encoder_path = encoder_path

        if load:
            self.le = load_encoder(encoder_path)
        else:
            self.le = LabelEncoder()

    def _get_targets(self):
        return ['team_1_win']

    def _get_features(self):
        return ['team_1_id', 'team_2_id', 'patch']

    def preprocess_input(self, data, is_train = False):
        all_ids = np.concatenate([data['team_1_id'], data['team_2_id']])

        if is_train:
            self.le.fit(all_ids)
            save_encoder(self.le, self.encoder_path)

        # data['team_1_id'] = self.le.transform(data['team_1_id'])
        # data['team_2_id'] = self.le.transform(data['team_2_id'])
        data = data[['team_1_id', 'team_2_id', 'patch']]
        return data


class OnlyHeroesBinaryDataLoader(BaseDataLoader):
    def __init__(self, df, load = False, encoder_path = 'ML/encoders/OnlyHeroesBinaryDataLoader_encoder.pkl'):
        super().__init__(df)
        self.encoder_path = encoder_path

        if load:
            self.le = load_encoder(self.encoder_path)
        else:
            self.le = LabelEncoder()
        
    def _get_targets(self):
        return ['team_1_win']

    def _get_features(self):
        return ['radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5',
                'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10', 
                'patch']

    def preprocess_input(self, data, is_train = False):
        # Создаем отдельные столбцы для каждого героя с его хэшем
        hero_columns = ['radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5',
                       'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10']
        
        all_ids = np.concatenate([data[col] for col in hero_columns])
        
        if is_train:
            self.le.fit(all_ids)
            save_encoder(self.le, self.encoder_path)

        # Трансформируем хэши через энкодер
        # for col in hero_columns:
        #     data[col] = self.le.transform(data[col])

        # Возвращаем только нужные столбцы
        data = data[['patch'] + hero_columns]
        return data
    

class THPBinaryDataLoader(BaseDataLoader):
    def __init__(self, df, load = False, encoder_path_heroes = 'ML/encoders/THPBinaryDataLoader_encoder_heroes.pkl', encoder_path_players = 'ML/encoders/THPBinaryDataLoader_encoder_players.pkl'):
        super().__init__(df)
        self.encoder_path_heroes = encoder_path_heroes
        self.encoder_path_players = encoder_path_players

        if load:
            self.le_heroes = load_encoder(self.encoder_path_heroes)
            self.le_players = load_encoder(self.encoder_path_players)
        else:
            self.le_heroes = LabelEncoder()
            self.le_players = LabelEncoder()

    def _get_targets(self):
        return ['team_1_win']

    def _get_features(self):
        return ['radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5',
                'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10',
                'radiant_player_1', 'radiant_player_2',	'radiant_player_3',	
                'radiant_player_4',	'radiant_player_5',	'dire_player_6', 
                'dire_player_7','dire_player_8', 'dire_player_9', 
                'dire_player_10', 'patch']
    
    def preprocess_input(self, data, is_train = False):


        hero_columns = ['radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5',
                       'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10']
        
        all_ids = np.concatenate([data[col] for col in hero_columns])
        
        if is_train:
            self.le_heroes.fit(all_ids)
            save_encoder(self.le_heroes, self.encoder_path_heroes)

        # Трансформируем хэши через энкодер
        # for col in hero_columns:
        #     data[col] = self.le_heroes.transform(data[col])

        player_columns = ['radiant_player_1', 'radiant_player_2', 'radiant_player_3', 'radiant_player_4', 'radiant_player_5',
                         'dire_player_6', 'dire_player_7', 'dire_player_8', 'dire_player_9', 'dire_player_10']
        
        all_ids_players = np.concatenate([data[col] for col in player_columns])
        
        if is_train:
            self.le_players.fit(all_ids_players)
            save_encoder(self.le_players, self.encoder_path_players)
        
        # for col in player_columns:
        #     data[col] = self.le_players.transform(data[col])

        data = data[['patch'] + hero_columns + player_columns]
        return data

