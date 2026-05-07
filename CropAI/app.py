from flask import Flask, render_template, request, jsonify
import pickle
import json

app = Flask(__name__)

# Load the model
with open('code/crop_model.pkl', 'rb') as f:
    bundle = pickle.load(f)
    model = bundle['model']
    label_encoder = bundle['label_encoder']
    features = bundle['features']

@app.route('/')
def index():
    return render_template('app.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    try:
        N = float(data['N'])
        P = float(data['P'])
        K = float(data['K'])
        temperature = float(data['temperature'])
        humidity = float(data['humidity'])
        ph = float(data['ph'])
        rainfall = float(data['rainfall'])
        
        X = [[N, P, K, temperature, humidity, ph, rainfall]]
        pred_idx = model.predict(X)[0]
        proba = model.predict_proba(X)[0]
        
        crop = label_encoder.classes_[pred_idx]
        confidence = round(proba[pred_idx] * 100, 2)
        
        # Get top 3 predictions
        top3 = sorted(zip(label_encoder.classes_, proba), key=lambda x: -x[1])[:3]
        
        return jsonify({
            'success': True,
            'predicted_crop': crop,
            'confidence': confidence,
            'top_3': [(c, round(p*100, 2)) for c, p in top3]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
