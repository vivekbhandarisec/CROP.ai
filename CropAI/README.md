# 🌱 CropAI — Intelligent Crop Recommendation System

An AI-powered system that predicts the best crop to grow based on soil and climate parameters, with an intelligent chatbot for dataset insights.

## 🚀 Live Demo
Open `code/app.html` in a browser for the full interactive system.

## 📁 Project Structure
```
CropAI/
├── code/
│   ├── train_model.py          # Train the Random Forest model
│   ├── predict.py              # Single prediction utility
│   ├── generate_predictions.py # Batch predictions on test set
│   └── app.html                # Full interactive web app (no server needed)
├── predictions.csv             # Generated predictions (add test CSV first)
├── README.md
└── requirements.txt
```

## 🧠 ML Model

- **Algorithm**: Random Forest Classifier (100 trees)
- **Test Accuracy**: 99.26%
- **Features**: N, P, K, temperature, humidity, pH, rainfall
- **Target**: label (22 crop classes)

### Feature Importance
| Feature     | Importance |
|-------------|-----------|
| Rainfall    | 22.79%    |
| Humidity    | 20.07%    |
| Potassium   | 17.50%    |
| Phosphorus  | 15.21%    |
| Nitrogen    | 10.91%    |
| Temperature | 8.02%     |
| pH          | 5.51%     |

## 🧹 Data Cleaning

The messy dataset had these issues — all fixed:
1. **Label case inconsistency**: `rice`, `Rice`, `RICE` → normalized to lowercase
2. **Missing values**: 67 rows with NaN in N, ph, rainfall columns → dropped
3. **Result**: 2,037 clean records, 22 unique crops

## 💬 Chatbot

The chatbot uses Claude claude-sonnet-4-20250514 via the Anthropic API with a rich system prompt containing all dataset statistics, crop profiles, and model performance data. It can answer natural language questions about the dataset.

## ⚙️ Setup & Usage

```bash
pip install -r requirements.txt

# Train model
python code/train_model.py

# Single prediction
python code/predict.py

# Batch predictions (when test data is provided)
python code/generate_predictions.py
```

## 🌾 Supported Crops
Apple, Banana, Blackgram, Chickpea, Coconut, Coffee, Cotton, Grapes, Jute, Kidney Beans, Lentil, Maize, Mango, Mothbeans, Mungbean, Muskmelon, Orange, Papaya, Pigeon Peas, Pomegranate, Rice, Watermelon
