from flask import Flask, render_template, request, jsonify
from ML.models.ensemble_utils import get_ensemble_prediction
from ML.models.calculate_combinations import init_models_list
from teams import teams_dict
from players import players_dict
from heroes import heroes_dict
import pandas as pd
import json

app = Flask(__name__)

def predict_ensemble(models_list, input_data):
    predictions_dict = {}
    for model_name, model_class, model_path in models_list:
        model = model_class(load=True)
        model.load_model(model_path)
        X_test = model.dataloader.preprocess_input(input_data, is_train=False)
        predictions = model.predict_proba(X_test)
        predictions_dict[model_name] = predictions
    return get_ensemble_prediction(predictions_dict)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/search')
def search():
    query = request.args.get('q', '').lower()
    search_type = request.args.get('type', '')
    
    if search_type == 'players':
        data = players_dict
    elif search_type == 'heroes':
        data = heroes_dict
    elif search_type == 'teams':
        data = teams_dict
    else:
        return jsonify([])
    
    # Фильтруем по запросу
    results = []
    for name, id_value in data.items():
        if query in name.lower():
            results.append({'name': name, 'id': id_value})
    
    # Сортируем по релевантности (начинающиеся с запроса выше)
    results.sort(key=lambda x: (not x['name'].lower().startswith(query), x['name']))
    
    return jsonify(results[:10])  # Возвращаем топ-10 результатов

@app.route('/api/lookup')
def lookup():
    """Поиск названия по ID"""
    try:
        item_id = int(request.args.get('id', ''))
        search_type = request.args.get('type', '')
        
        if search_type == 'players':
            data = players_dict
        elif search_type == 'heroes':
            data = heroes_dict
        elif search_type == 'teams':
            data = teams_dict
        else:
            return jsonify({'found': False})
        
        # Ищем ID в данных
        for name, id_value in data.items():
            if id_value == item_id:
                return jsonify({'found': True, 'name': name, 'id': id_value})
        
        return jsonify({'found': False})
        
    except (ValueError, TypeError):
        return jsonify({'found': False})

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        print(f"Получены данные для предсказания: {data}")
        
        # Создаем DataFrame
        df = pd.DataFrame(columns=[
            'team_1_id', 'team_2_id', 
            'radiant_hero_1', 'radiant_hero_2', 'radiant_hero_3', 'radiant_hero_4', 'radiant_hero_5', 
            'dire_hero_6', 'dire_hero_7', 'dire_hero_8', 'dire_hero_9', 'dire_hero_10', 
            'patch', 'radiant_player_1', 'radiant_player_2', 'radiant_player_3', 'radiant_player_4', 'radiant_player_5', 
            'dire_player_6', 'dire_player_7', 'dire_player_8', 'dire_player_9', 'dire_player_10'
        ])
        
        # Формируем данные для предсказания
        row_data = [
            data['team_1_id'], data['team_2_id'],
            *data['radiant_heroes'],
            *data['dire_heroes'],
            58,  # patch
            *data['radiant_players'],
            *data['dire_players']
        ]
        
        df.loc[len(df)] = row_data
        
        # Инициализируем модели и делаем предсказание
        models_list = init_models_list()
        prediction = predict_ensemble(models_list, df)
        
        print(f"Результат предсказания: {prediction}")
        print(f"Тип результата: {type(prediction)}")
        print(f"Форма результата: {prediction.shape if hasattr(prediction, 'shape') else 'нет формы'}")
        
        # Преобразуем numpy значения в обычные Python числа
        # prediction имеет форму (1, 2) где [0, 0] - вероятность победы Dire, [0, 1] - вероятность победы Radiant
        if hasattr(prediction, 'shape') and len(prediction.shape) == 2:
            # Если это 2D массив (n_samples, n_classes)
            radiant_prob = float(prediction[0, 1])  # Вероятность победы Radiant (второй класс)
            dire_prob = float(prediction[0, 0])     # Вероятность победы Dire (первый класс)
        elif hasattr(prediction, 'flatten'):
            # Если это 1D массив
            prediction_flat = prediction.flatten()
            if len(prediction_flat) >= 2:
                radiant_prob = float(prediction_flat[1])  # Вероятность победы Radiant
                dire_prob = float(prediction_flat[0])     # Вероятность победы Dire
            else:
                radiant_prob = float(prediction_flat[0]) if len(prediction_flat) > 0 else 0.0
                dire_prob = 1.0 - radiant_prob
        else:
            # Если это скаляр
            radiant_prob = float(prediction) if prediction is not None else 0.0
            dire_prob = 1.0 - radiant_prob
        
        return jsonify({
            'success': True,
            'radiant_win_probability': radiant_prob,
            'dire_win_probability': dire_prob
        })
        
    except Exception as e:
        print(f"Ошибка предсказания: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
