import pickle

with open('data/processed/cardiac_joins.pickle', 'rb') as f:
    try:
        data = pickle.load(f)
        print("Pickle loaded successfully!")
    except Exception as e:
        print(f"Error loading pickle: {e}")
