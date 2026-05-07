import pickle

with open('crop_model.pkl', 'rb') as f:
    bundle = pickle.load(f)
    print('Model info:')
    print(f'Features: {bundle["features"]}')
    print(f'Classes: {list(bundle["label_encoder"].classes_[:5])}...')
    print(f'Number of classes: {len(bundle["label_encoder"].classes_)}')
