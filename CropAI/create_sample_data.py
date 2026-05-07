import pandas as pd
import numpy as np

# Realistic crop-soil relationships
crop_profiles = {
    'rice': {'N': (60, 120), 'P': (30, 80), 'K': (30, 80), 'temp': (20, 30), 'humidity': (70, 95), 'ph': (5.5, 7.0), 'rainfall': (150, 250)},
    'wheat': {'N': (40, 80), 'P': (20, 50), 'K': (20, 50), 'temp': (15, 25), 'humidity': (40, 70), 'ph': (6.0, 7.5), 'rainfall': (50, 100)},
    'maize': {'N': (80, 140), 'P': (40, 90), 'K': (40, 90), 'temp': (20, 35), 'humidity': (50, 80), 'ph': (5.5, 7.5), 'rainfall': (60, 120)},
    'cotton': {'N': (50, 100), 'P': (25, 60), 'K': (25, 60), 'temp': (25, 35), 'humidity': (40, 60), 'ph': (6.0, 8.0), 'rainfall': (50, 100)},
    'grapes': {'N': (20, 50), 'P': (10, 30), 'K': (100, 180), 'temp': (15, 25), 'humidity': (40, 70), 'ph': (6.0, 7.5), 'rainfall': (50, 100)},
    'apple': {'N': (30, 60), 'P': (15, 40), 'K': (80, 150), 'temp': (10, 20), 'humidity': (50, 80), 'ph': (5.5, 7.0), 'rainfall': (80, 150)},
    'banana': {'N': (100, 150), 'P': (50, 100), 'K': (200, 300), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (6.0, 7.5), 'rainfall': (150, 250)},
    'mango': {'N': (40, 80), 'P': (20, 50), 'K': (30, 60), 'temp': (25, 35), 'humidity': (50, 80), 'ph': (5.5, 7.0), 'rainfall': (100, 200)},
    'orange': {'N': (30, 60), 'P': (15, 40), 'K': (50, 100), 'temp': (20, 30), 'humidity': (50, 80), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'coconut': {'N': (20, 50), 'P': (10, 30), 'K': (20, 50), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (5.0, 7.0), 'rainfall': (150, 250)},
    'papaya': {'N': (50, 100), 'P': (25, 60), 'K': (30, 60), 'temp': (25, 35), 'humidity': (60, 80), 'ph': (5.5, 7.0), 'rainfall': (100, 200)},
    'watermelon': {'N': (20, 50), 'P': (10, 30), 'K': (20, 50), 'temp': (20, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (50, 100)},
    'muskmelon': {'N': (20, 50), 'P': (10, 30), 'K': (20, 50), 'temp': (20, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (50, 100)},
    'chickpea': {'N': (10, 30), 'P': (40, 80), 'K': (20, 50), 'temp': (15, 25), 'humidity': (30, 60), 'ph': (6.0, 8.0), 'rainfall': (40, 80)},
    'kidney beans': {'N': (20, 50), 'P': (40, 80), 'K': (20, 50), 'temp': (15, 25), 'humidity': (40, 70), 'ph': (6.0, 7.5), 'rainfall': (60, 120)},
    'pigeon pea': {'N': (10, 30), 'P': (20, 50), 'K': (10, 30), 'temp': (20, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (60, 120)},
    'lentil': {'N': (10, 30), 'P': (40, 80), 'K': (20, 50), 'temp': (15, 25), 'humidity': (30, 60), 'ph': (6.0, 8.0), 'rainfall': (40, 80)},
    'moth beans': {'N': (10, 30), 'P': (20, 50), 'K': (10, 30), 'temp': (25, 35), 'humidity': (30, 60), 'ph': (6.0, 8.0), 'rainfall': (40, 80)},
    'mung bean': {'N': (10, 30), 'P': (20, 50), 'K': (10, 30), 'temp': (25, 35), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (60, 120)},
    'black mash': {'N': (10, 30), 'P': (20, 50), 'K': (10, 30), 'temp': (20, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (60, 120)},
    'pomegranate': {'N': (20, 50), 'P': (10, 30), 'K': (30, 60), 'temp': (20, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0), 'rainfall': (50, 100)},
    'jute': {'N': (40, 80), 'P': (20, 50), 'K': (20, 50), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (5.5, 7.0), 'rainfall': (150, 250)}
}

data = []
for crop, ranges in crop_profiles.items():
    for _ in range(100):  # 100 samples per crop
        N = np.random.uniform(ranges['N'][0], ranges['N'][1])
        P = np.random.uniform(ranges['P'][0], ranges['P'][1])
        K = np.random.uniform(ranges['K'][0], ranges['K'][1])
        temp = np.random.uniform(ranges['temp'][0], ranges['temp'][1])
        humidity = np.random.uniform(ranges['humidity'][0], ranges['humidity'][1])
        ph = np.random.uniform(ranges['ph'][0], ranges['ph'][1])
        rainfall = np.random.uniform(ranges['rainfall'][0], ranges['rainfall'][1])
        data.append([N, P, K, temp, humidity, ph, rainfall, crop])

df = pd.DataFrame(data, columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall', 'label'])
df.to_csv('Crop_recommendation_messy.csv', index=False)
print(f'Created realistic training data with {len(df)} samples and {df["label"].nunique()} crops')
print('Sample data:')
print(df.head())
