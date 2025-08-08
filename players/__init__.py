import requests
import json
import os

if not os.path.exists('players.json'):
    url = 'https://api.opendota.com/api/proPlayers'
    same_name_idx = 0
    response = requests.get(url)
    json_data = response.json()

    players_dict = {}
    for player in json_data:
        if player['name'] not in players_dict:
            players_dict[player['name']] = player['account_id']
            
        else:
            if isinstance(players_dict[player['name']], list):
                players_dict[player['name']].append(player['account_id'])
            else:
                players_dict[player['name']] = [players_dict[player['name']]]
                players_dict[player['name']].append(player['account_id'])

    # INSERT_YOUR_CODE
    with open('players.json', 'w', encoding='utf-8') as f:
        json.dump(players_dict, f, ensure_ascii=False, indent=4)
else:
    # INSERT_YOUR_CODE
    with open('players.json', 'r', encoding='utf-8') as f:
        players_dict = json.load(f)
__all__ = [players_dict]