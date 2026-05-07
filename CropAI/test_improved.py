from code.predict import predict_crop

# Test with the same parameters that gave low confidence before
result = predict_crop(N=50, P=40, K=50, temperature=25, humidity=70, ph=6.5, rainfall=100)

print('🎯 IMPROVED PREDICTION RESULTS:')
print(f'Predicted Crop: {result["predicted_crop"]}')
print(f'Confidence: {result["confidence"]}%')
print()
print('🏆 Top 3 Recommendations:')
for i, (crop, conf) in enumerate(result['top_3'], 1):
    print(f'{i}. {crop}: {conf}%')
