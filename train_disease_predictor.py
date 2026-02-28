"""
Train Disease Prediction Model using Real Disease Dataset
Uses Random Forest Classifier for optimal performance
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import os

print("="*70)
print("DISEASE PREDICTION MODEL TRAINING")
print("="*70)

# Load the disease dataset
print("\nLoading disease dataset...")
df = pd.read_csv('data/Final_Augmented_dataset_Diseases_and_Symptoms.csv/Final_Augmented_dataset_Diseases_and_Symptoms.csv')

print(f"Dataset loaded: {len(df)} rows")
print(f"Total columns: {len(df.columns)}")
print(f"\nDisease distribution:")
print(df['diseases'].value_counts().head(10))

# Prepare features and target
print("\nPreparing features...")

# Get all symptom columns (excluding 'diseases')
symptom_columns = [col for col in df.columns if col != 'diseases']
print(f"Number of symptoms: {len(symptom_columns)}")

# Features (symptoms)
X = df[symptom_columns].fillna(0)

# Target (diseases)
y = df['diseases']

print(f"\nUnique diseases: {y.nunique()}")
print(f"Sample diseases: {y.unique()[:10]}")

# Encode disease labels
le_disease = LabelEncoder()
y_encoded = le_disease.fit_transform(y)

print(f"\nDisease labels encoded: {len(le_disease.classes_)} classes")

# Split data (no stratification due to many rare diseases)
print("\nSplitting data (75% train, 25% test)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.25, random_state=42
)

print(f"Training samples: {len(X_train)}")
print(f"Test samples: {len(X_test)}")

# Scale features
print("\nScaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train Random Forest Classifier
print("\nTraining Random Forest Classifier...")
print("Configuration:")
print("  - Estimators: 200 trees")
print("  - Max depth: 20")
print("  - Min samples split: 5")
print("  - Min samples leaf: 2")

rf_disease = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1,
    verbose=1
)

rf_disease.fit(X_train_scaled, y_train)

# Evaluate on test set
print("\n\nEvaluating model...")
y_pred = rf_disease.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nTest Accuracy: {accuracy:.2%}")

# Cross-validation
print("\nPerforming 5-fold cross-validation...")
cv_scores = cross_val_score(rf_disease, X_train_scaled, y_train, cv=5, verbose=1, n_jobs=-1)
print(f"Cross-validation scores: {cv_scores}")
print(f"Mean CV Accuracy: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")

# Feature importance
print("\nTop 20 Most Important Symptoms:")
feature_importance = pd.DataFrame({
    'symptom': symptom_columns,
    'importance': rf_disease.feature_importances_
}).sort_values('importance', ascending=False)

for idx, row in feature_importance.head(20).iterrows():
    print(f"  {row['symptom']}: {row['importance']:.4f}")

# Classification report for top diseases
print("\nClassification Report (Top 10 Diseases):")
top_10_diseases = df['diseases'].value_counts().head(10).index
top_10_indices = [i for i, disease in enumerate(le_disease.classes_) if disease in top_10_diseases]

# Filter predictions for top 10 diseases
mask = np.isin(y_test, top_10_indices)
if mask.sum() > 0:
    y_test_filtered = y_test[mask]
    y_pred_filtered = y_pred[mask]
    
    print(classification_report(
        y_test_filtered, 
        y_pred_filtered, 
        target_names=[le_disease.classes_[i] for i in top_10_indices],
        zero_division=0
    ))

# Save model
models_dir = 'ml_models'
if not os.path.exists(models_dir):
    os.makedirs(models_dir)

print("\nSaving model...")
model_data = {
    'model': rf_disease,
    'scaler': scaler,
    'label_encoder': le_disease,
    'symptom_columns': symptom_columns,
    'accuracy': accuracy,
    'cv_score': cv_scores.mean(),
    'cv_std': cv_scores.std(),
    'feature_importance': feature_importance.to_dict(),
    'n_diseases': len(le_disease.classes_),
    'n_symptoms': len(symptom_columns)
}

with open(os.path.join(models_dir, 'disease_predictor.pkl'), 'wb') as f:
    pickle.dump(model_data, f)

print(f"Model saved: ml_models/disease_predictor.pkl")

# Create symptom mapping for easy lookup
print("\nCreating symptom-disease mapping...")
symptom_disease_map = {}
for symptom in symptom_columns:
    # Get diseases associated with this symptom
    diseases_with_symptom = df[df[symptom] == 1]['diseases'].value_counts().head(5)
    symptom_disease_map[symptom] = diseases_with_symptom.to_dict()

with open(os.path.join(models_dir, 'symptom_disease_map.pkl'), 'wb') as f:
    pickle.dump(symptom_disease_map, f)

print(f"Symptom mapping saved: ml_models/symptom_disease_map.pkl")

# Summary
print("\n" + "="*70)
print("TRAINING COMPLETE - SUMMARY")
print("="*70)
print(f"\nDisease Prediction Model:")
print(f"  Algorithm: Random Forest Classifier")
print(f"  Test Accuracy: {accuracy:.2%}")
print(f"  Cross-Validation: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
print(f"  Number of Diseases: {len(le_disease.classes_)}")
print(f"  Number of Symptoms: {len(symptom_columns)}")
print(f"  Training Samples: {len(X_train)}")
print(f"  Test Samples: {len(X_test)}")

print("\nTop 5 Most Common Diseases:")
for disease, count in df['diseases'].value_counts().head(5).items():
    print(f"  {disease}: {count} cases")

print("\n" + "="*70)
print("DISEASE PREDICTOR READY FOR VITALIZEAI!")
print("="*70)

print("\nUsage:")
print("  - Users can input their symptoms")
print("  - Model predicts potential diseases")
print("  - Provides risk assessment and recommendations")
print("  - Integrated with AI-Driven Disease Prevention Advisor")

