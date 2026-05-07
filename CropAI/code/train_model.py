import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle, json

df = pd.read_csv('../Crop_recommendation_realistic.csv')
df['label'] = df['label'].str.lower().str.strip()
df = df.dropna()
print(f"Clean records: {len(df)}, Crops: {df['label'].nunique()}")

FEATURES = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
X = df[FEATURES]
le = LabelEncoder()
y = le.fit_transform(df['label'])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
rf = RandomForestClassifier(n_estimators=500, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)

y_pred = rf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\nTest Accuracy: {acc*100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

print("\nFeature Importances:")
for feat, imp in sorted(zip(FEATURES, rf.feature_importances_), key=lambda x: -x[1]):
    print(f"  {feat}: {imp*100:.2f}%")

with open('crop_model.pkl', 'wb') as f:
    pickle.dump({'model': rf, 'label_encoder': le, 'features': FEATURES}, f)
print("\nModel saved to crop_model.pkl")
