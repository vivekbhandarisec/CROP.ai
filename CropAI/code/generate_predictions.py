import pandas as pd
import pickle

def generate_predictions(test_csv, model_path='crop_model.pkl', output_csv='predictions.csv'):
    with open(model_path, 'rb') as f:
        bundle = pickle.load(f)
    rf, le, features = bundle['model'], bundle['label_encoder'], bundle['features']
    
    df = pd.read_csv(test_csv)
    X = df[features]
    preds = le.inverse_transform(rf.predict(X))
    proba = rf.predict_proba(X).max(axis=1)
    
    out = df.copy()
    out['predicted_label'] = preds
    out['confidence'] = (proba * 100).round(2)
    out.to_csv(output_csv, index=False)
    print(f"Predictions saved to {output_csv} ({len(out)} rows)")
    return out

if __name__ == '__main__':
    generate_predictions('test_data.csv')
