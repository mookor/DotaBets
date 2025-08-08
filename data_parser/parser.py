import requests
from db.database import TeamsDatabase
from datetime import datetime, timedelta
from tqdm import tqdm
import time


class Parser:
    def __init__(self, url: str, api_key:str = None, days_limit: int = 300):
        self.BASE_URL = url
        self.days_limit = days_limit
        self.api_key = api_key


    def get_teams(self):
        response = requests.get(f"{self.BASE_URL}/teams")
        return response.json()
    
    def get_team_by_id(self, team_id: int):
        response = requests.get(f"{self.BASE_URL}/teams/{team_id}")
        return response.json()
    
    def get_team_matches(self, team_id: int):
        response = requests.get(f"{self.BASE_URL}/teams/{team_id}/matches")
        return response.json()
    
    def get_match_by_id(self, match_id: int):
        response = requests.get(f"{self.BASE_URL}/matches/{match_id}")
        return response.json()


    def parse_teams(self):
        db = TeamsDatabase("teams2.db")

        teams = self.get_teams()
        now = datetime.now()
        teams = [team for team in teams if not now - datetime.fromtimestamp(team['last_match_time']) > timedelta(days=self.days_limit)]
        for team in teams:
            team.pop('tag')
            team.pop('logo_url')
        
        db.bulk_upsert_teams(teams)
        db.close()

    def parse_matches(self):
        db = TeamsDatabase("teams2.db")
        teams = db.get_all_teams()
        teams_ids = [team.team_id for team in teams]
        teams_names = [team.name for team in teams]

        matches_in_db = db.get_all_matches()

        try:
            matches_set = set([match.match_id for match in matches_in_db])
        except:
            matches_set = set()

        matches_list = []
        now = datetime.now()
        team_count = 0
        for team_id, team_name in tqdm(zip(teams_ids, teams_names)):

            while True:
                matches = self.get_team_matches(team_id)
                if 'error' not in matches:
                    break
                else:
                    tqdm.write(f"minute rate limit exceeded")
                    time.sleep(61)

            team_count += 1
            for match in  tqdm(matches):
                try:
                    match_data = {}
                    start_time = datetime.fromtimestamp(match['start_time'])

                    if now - start_time > timedelta(days=self.days_limit):
                        break

                    if match['match_id'] in matches_set:
                        continue

                    match_data['match_id'] = match['match_id']

                    is_radiant = match['radiant']
                    if is_radiant:
                        match_data['team_1_id'] = team_id
                        match_data['team_2_id'] = match['opposing_team_id']
                        match_data['team_1_name'] = team_name
                        match_data['team_2_name'] = match['opposing_team_name']
                    else:
                        match_data['team_1_id'] = match['opposing_team_id']
                        match_data['team_2_id'] = team_id
                        match_data['team_1_name'] = match['opposing_team_name']
                        match_data['team_2_name'] = team_name
                    
                    
                    match_data['team_1_score'] = match['radiant_score']
                    match_data['team_2_score'] = match['dire_score']
                    match_data['team_1_win'] = match['radiant_win']
                    match_data['team_2_win'] = not match['radiant_win']
                    match_data['start_time'] = match['start_time']
                    match_data['duration'] = match['duration']
                    match_data['end_time'] = match['start_time'] + match['duration']
                    match_data['match_id'] = match['match_id']

                    
                    while True:

                        players_data = self.get_match_by_id(match['match_id'])
                        if 'error' not in players_data:
                            break
                        else:
                            tqdm.write(f"minute rate limit exceeded")
                            time.sleep(61)

                    players_data = players_data['players']
                    match_data['patch'] = players_data[0]['patch']
                    players_data = self._get_hero_and_player(players_data)
                    
                    # INSERT_YOUR_CODE
                    for key, value in players_data.items():
                        match_data[key] = value


                    # matches_list.append(match_data)
                    matches_set.add(match['match_id'])

                    db.upsert_match(match_data)
                except:
                    tqdm.write(f"Exception occurred while processing match {match.get('match_id', 'unknown')}:")
                    continue
            tqdm.write(f"processed {team_count}/{len(teams_ids)} teams")
        # db.bulk_upsert_matches(matches_list)
        db.close()

    def _get_hero_and_player(self, players_data: dict):
        players_data = [(player['account_id'] , player['hero_id'], player['team_number']) for player in players_data]
        players_data_dict = {}
        count = 1
        for player_id, hero_id, side in players_data:
            if side == 0:
                players_data_dict[f'radiant_player_{count}'] = player_id
                players_data_dict[f'radiant_hero_{count}'] = hero_id
                count += 1
            else:
                players_data_dict[f'dire_player_{count}'] = player_id
                players_data_dict[f'dire_hero_{count}'] = hero_id
                count += 1


        return players_data_dict


        
    