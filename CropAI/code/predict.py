import pickle, json
import numpy as np

def load_model(path='crop_model.pkl'):
    with open(path, 'rb') as f:
        return pickle.load(f)

def predict_crop(N, P, K, temperature, humidity, ph, rainfall, model_path='crop_model.pkl'):
    bundle = load_model(model_path)
    rf = bundle['model']
    le = bundle['label_encoder']
    features = bundle['features']
    
    X = [[N, P, K, temperature, humidity, ph, rainfall]]
    pred_idx = rf.predict(X)[0]
    proba = rf.predict_proba(X)[0]
    
    crop = le.classes_[pred_idx]
    confidence = round(proba[pred_idx] * 100, 2)
    
    top3 = sorted(zip(le.classes_, proba), key=lambda x: -x[1])[:3]
    
    return {
        'predicted_crop': crop,
        'confidence': confidence,
        'top_3': [(c, round(p*100,2)) for c,p in top3]
    }

if __name__ == '__main__':
    result = predict_crop(N=90, P=42, K=43, temperature=20.8,
                          humidity=82, ph=6.5, rainfall=202)
    print(f"Predicted Crop: {result['predicted_crop'].title()}")
    print(f"Confidence: {result['confidence']}%")
    print("Top 3 predictions:")
    for crop, conf in result['top_3']:
        print(f"  {crop.title()}: {conf}%")
