import pickle

def save_encoder(encoder, filepath):
    """Сохраняет LabelEncoder в файл"""
    with open(filepath, 'wb') as f:
        pickle.dump(encoder, f)
    print(f"LabelEncoder сохранён в {filepath}")

def load_encoder(filepath):
    """Загружает LabelEncoder из файла"""
    with open(filepath, 'rb') as f:
        le = pickle.load(f)
    print(f"LabelEncoder загружен из {filepath}")
    return le 