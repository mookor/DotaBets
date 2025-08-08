import requests
import json
import os

if not os.path.exists('heroes.json'):
    url = 'https://api.opendota.com/api/heroes'

    response = requests.get(url)
    json_data = response.json()

    heroes_dict = {}
    for hero in json_data:
        heroes_dict[hero['localized_name']] = hero['id']

    # INSERT_YOUR_CODE
    with open('heroes.json', 'w', encoding='utf-8') as f:
        json.dump(heroes_dict, f, ensure_ascii=False, indent=4)
else:
    # INSERT_YOUR_CODE
    with open('heroes.json', 'r', encoding='utf-8') as f:
        heroes_dict = json.load(f)
__all__ = [heroes_dict]