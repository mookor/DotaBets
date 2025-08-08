from db.database import TeamsDatabase


import requests
import json
import os

if not os.path.exists('teams.json'):
    teams = TeamsDatabase("teams.db").get_all_teams()

    teams_dict = {}
    for team in teams:
        if team.name == 'Ghost Sheep':
            zxc =1 
        if team.name not in teams_dict:
            teams_dict[team.name] = team.team_id

        else:
            if isinstance(teams_dict[team.name], list):
                teams_dict[team.name].append(team.team_id)
            else:
                teams_dict[team.name] = [teams_dict[team.name]]
                teams_dict[team.name].append(team.team_id)

    with open('teams.json', 'w', encoding='utf-8') as f:
        json.dump(teams_dict, f, ensure_ascii=False, indent=4)
else:
    with open('teams.json', 'r', encoding='utf-8') as f:
        teams_dict = json.load(f)

__all__ = [teams_dict]