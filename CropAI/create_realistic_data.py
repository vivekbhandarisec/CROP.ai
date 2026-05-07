import pandas as pd
import numpy as np

# Realistic crop requirements based on agricultural knowledge
crop_requirements = {
    'rice': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 30), 'humidity': (80, 95), 'ph': (5.5, 7.0), 'rainfall': (150, 250)},
    'wheat': {'N': (100, 140), 'P': (40, 60), 'K': (30, 50), 'temp': (15, 25), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (75, 125)},
    'maize': {'N': (80, 120), 'P': (40, 60), 'K': (30, 50), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (5.5, 7.0), 'rainfall': (60, 100)},
    'cotton': {'N': (60, 100), 'P': (30, 50), 'K': (40, 60), 'temp': (25, 35), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (50, 80)},
    'chickpea': {'N': (20, 40), 'P': (40, 60), 'K': (20, 40), 'temp': (15, 25), 'humidity': (40, 60), 'ph': (6.0, 8.0), 'rainfall': (40, 70)},
    'kidney beans': {'N': (20, 40), 'P': (40, 60), 'K': (20, 40), 'temp': (18, 27), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 100)},
    'pigeon pea': {'N': (20, 40), 'P': (20, 40), 'K': (20, 40), 'temp': (20, 30), 'humidity': (50, 70), 'ph': (5.5, 7.5), 'rainfall': (60, 90)},
    'moth beans': {'N': (20, 40), 'P': (20, 40), 'K': (20, 40), 'temp': (25, 35), 'humidity': (40, 60), 'ph': (6.5, 8.5), 'rainfall': (30, 50)},
    'mung bean': {'N': (20, 40), 'P': (20, 40), 'K': (20, 40), 'temp': (25, 35), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 90)},
    'black mash': {'N': (20, 40), 'P': (20, 40), 'K': (20, 40), 'temp': (20, 30), 'humidity': (50, 70), 'ph': (6.0, 7.5), 'rainfall': (50, 80)},
    'lentil': {'N': (20, 40), 'P': (20, 40), 'K': (20, 40), 'temp': (15, 25), 'humidity': (40, 60), 'ph': (6.0, 7.5), 'rainfall': (40, 70)},
    'pomegranate': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (20, 35), 'humidity': (40, 60), 'ph': (6.0, 7.5), 'rainfall': (40, 60)},
    'banana': {'N': (100, 140), 'P': (40, 60), 'K': (100, 140), 'temp': (25, 35), 'humidity': (75, 90), 'ph': (6.0, 7.5), 'rainfall': (150, 250)},
    'mango': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (24, 35), 'humidity': (50, 80), 'ph': (5.5, 7.5), 'rainfall': (75, 150)},
    'grapes': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (15, 25), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 100)},
    'watermelon': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (50, 80)},
    'muskmelon': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (50, 80)},
    'apple': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (15, 25), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 100)},
    'orange': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (6.0, 7.5), 'rainfall': (60, 100)},
    'papaya': {'N': (100, 140), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 35), 'humidity': (70, 90), 'ph': (6.0, 7.5), 'rainfall': (150, 250)},
    'coconut': {'N': (60, 100), 'P': (20, 40), 'K': (40, 60), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (5.5, 7.0), 'rainfall': (150, 250)},
    'jute': {'N': (80, 120), 'P': (40, 60), 'K': (40, 60), 'temp': (20, 30), 'humidity': (70, 90), 'ph': (6.0, 7.5), 'rainfall': (150, 250)}
}

np.random.seed(42)
data = []

for crop, req in crop_requirements.items():
    # Generate 50 samples per crop with realistic ranges
    for _ in range(50):
        N = np.random.uniform(req['N'][0], req['N'][1])
        P = np.random.uniform(req['P'][0], req['P'][1])
        K = np.random.uniform(req['K'][0], req['K'][1])
        temp = np.random.uniform(req['temp'][0], req['temp'][1])
        humidity = np.random.uniform(req['humidity'][0], req['humidity'][1])
        ph = np.random.uniform(req['ph'][0], req['ph'][1])
        rainfall = np.random.uniform(req['rainfall'][0], req['rainfall'][1])

        # Add some noise (±10%) to make it more realistic
        noise = 0.1
        N *= np.random.uniform(1-noise, 1+noise)
        P *= np.random.uniform(1-noise, 1+noise)
        K *= np.random.uniform(1-noise, 1+noise)
        temp *= np.random.uniform(1-noise, 1+noise)
        humidity *= np.random.uniform(1-noise, 1+noise)
        ph *= np.random.uniform(1-noise, 1+noise)
        rainfall *= np.random.uniform(1-noise, 1+noise)

        data.append([round(N, 1), round(P, 1), round(K, 1), round(temp, 1),
                    round(humidity, 1), round(ph, 1), round(rainfall, 1), crop])

df = pd.DataFrame(data, columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall', 'label'])
df.to_csv('Crop_recommendation_realistic.csv', index=False)
print(f'Created realistic training data with {len(df)} samples and {df["label"].nunique()} crops')
print('Sample data:')
print(df.head())
print()
print('Crop distribution:')
print(df['label'].value_counts().head())
