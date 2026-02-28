"""
VitalizeAI - Train All ML Models using Real Datasets
Random Forest Classifier for optimal performance
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, r2_score, mean_squared_error
import pickle
import os
from datetime import datetime

def clean_numeric(value):
    """Remove 'g' suffix and convert to float"""
    if pd.isna(value):
        return 0.0
    if isinstance(value, str):
        return float(value.replace('g', '').strip())
    return float(value)

print("="*70)
print("VITALIZEAI - ML MODEL TRAINING WITH REAL DATASETS")
print("="*70)

# Create models directory
models_dir = 'ml_models'
if not os.path.exists(models_dir):
    os.makedirs(models_dir)

results = []

# ========================================================================
# 1. MOOD-BASED FOOD RECOMMENDER
# ========================================================================
print("\n1. Training MOOD-BASED FOOD RECOMMENDER...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    print(f"   Dataset: {len(df)} rows")
    
    # Clean numeric columns
    df['Protein_clean'] = df['Protein'].apply(clean_numeric)
    df['Carbs_clean'] = df['Carbohydrates (Carbs)'].apply(clean_numeric)
    df['Fat_clean'] = df['Total Fat'].apply(clean_numeric)
    df['Sugars_clean'] = df['Total Sugars'].apply(clean_numeric)
    
    # Clean data
    df_clean = df.dropna(subset=['Mood'])
    
    # Encode mood
    le_mood = LabelEncoder()
    df_clean['Mood_encoded'] = le_mood.fit_transform(df_clean['Mood'])
    
    # Features
    X = df_clean[['Protein_clean', 'Carbs_clean', 'Fat_clean', 'Sugars_clean']]
    y = df_clean['Mood_encoded']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train
    rf = RandomForestClassifier(
        n_estimators=150, max_depth=12, min_samples_split=5,
        random_state=42, n_jobs=-1
    )
    rf.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    cv_scores = cross_val_score(rf, X_train_scaled, y_train, cv=5)
    
    print(f"   [OK] Accuracy: {accuracy:.2%} | CV: {cv_scores.mean():.2%}")
    print(f"   Mood categories: {list(le_mood.classes_)}")
    
    # Save
    with open(os.path.join(models_dir, 'mood_food_recommender.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf, 'scaler': scaler, 'label_encoder': le_mood,
            'accuracy': accuracy, 'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Mood-Based Food Recommender', accuracy, cv_scores.mean()))
    print("   Model saved!")
    
except Exception as e:
    print(f"   Error: {e}")

# ========================================================================
# 2. ENERGY LEVEL PREDICTOR
# ========================================================================
print("\n2. Training ENERGY LEVEL PREDICTOR...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean numeric columns
    df['Protein_clean'] = df['Protein'].apply(clean_numeric)
    df['Carbs_clean'] = df['Carbohydrates (Carbs)'].apply(clean_numeric)
    df['Fat_clean'] = df['Total Fat'].apply(clean_numeric)
    df['Calories_clean'] = pd.to_numeric(df['Calories'], errors='coerce')
    
    df_clean = df.dropna(subset=['Energy'])
    
    # Encode energy
    le_energy = LabelEncoder()
    df_clean['Energy_encoded'] = le_energy.fit_transform(df_clean['Energy'])
    
    # Features
    X = df_clean[['Protein_clean', 'Carbs_clean', 'Fat_clean', 'Calories_clean']].fillna(0)
    y = df_clean['Energy_encoded']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train
    rf = RandomForestClassifier(
        n_estimators=150, max_depth=10, min_samples_split=5,
        random_state=42, n_jobs=-1
    )
    rf.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    cv_scores = cross_val_score(rf, X_train_scaled, y_train, cv=5)
    
    print(f"   [OK] Accuracy: {accuracy:.2%} | CV: {cv_scores.mean():.2%}")
    print(f"   Energy levels: {list(le_energy.classes_)}")
    
    # Save
    with open(os.path.join(models_dir, 'energy_level_predictor.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf, 'scaler': scaler, 'label_encoder': le_energy,
            'accuracy': accuracy, 'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Energy Level Predictor', accuracy, cv_scores.mean()))
    print("   Model saved!")
    
except Exception as e:
    print(f"   Error: {e}")

# ========================================================================
# 3. EATING BEHAVIOR CLASSIFIER
# ========================================================================
print("\n3. Training EATING BEHAVIOR CLASSIFIER...")
print("-" * 70)

try:
    df = pd.read_csv('data/food_choices.csv', encoding='latin-1')
    print(f"   Dataset: {len(df)} rows")
    
    # Create features
    df['fruit_score'] = pd.to_numeric(df['fruit_day'], errors='coerce').fillna(2)
    df['veggie_score'] = pd.to_numeric(df['veggies_day'], errors='coerce').fillna(2)
    df['calories_score'] = pd.to_numeric(df['calories_day'], errors='coerce').fillna(2000) / 500
    
    # Calculate behavior score
    df['behavior_score'] = (
        df['fruit_score'] * 20 +
        df['veggie_score'] * 20 +
        df['calories_score'] * 10
    )
    
    # Classify
    def classify_behavior(score):
        if score >= 80:
            return 'excellent'
        elif score >= 60:
            return 'good'
        elif score >= 40:
            return 'moderate'
        else:
            return 'needs_improvement'
    
    df['behavior_class'] = df['behavior_score'].apply(classify_behavior)
    
    # Features
    X = df[['fruit_score', 'veggie_score', 'calories_score']].fillna(2)
    y = df['behavior_class']
    
    # Remove NaN
    mask = ~(X.isna().any(axis=1) | y.isna())
    X = X[mask]
    y = y[mask]
    
    if len(X) >= 50:
        # Split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42, stratify=y
        )
        
        # Train
        rf = RandomForestClassifier(
            n_estimators=100, max_depth=8, min_samples_split=4,
            random_state=42, n_jobs=-1
        )
        rf.fit(X_train, y_train)
        
        # Evaluate
        y_pred = rf.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        cv_scores = cross_val_score(rf, X_train, y_train, cv=5)
        
        print(f"   [OK] Accuracy: {accuracy:.2%} | CV: {cv_scores.mean():.2%}")
        
        # Save
        with open(os.path.join(models_dir, 'behavior_classifier.pkl'), 'wb') as f:
            pickle.dump({
                'model': rf, 'accuracy': accuracy, 'cv_score': cv_scores.mean()
            }, f)
        
        results.append(('Eating Behavior Classifier', accuracy, cv_scores.mean()))
        print("   Model saved!")
    else:
        print("   Insufficient data")
    
except Exception as e:
    print(f"   Error: {e}")

# ========================================================================
# 4. CALORIE PREDICTOR
# ========================================================================
print("\n4. Training CALORIE PREDICTOR...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean data
    df['Protein_clean'] = df['Protein'].apply(clean_numeric)
    df['Carbs_clean'] = df['Carbohydrates (Carbs)'].apply(clean_numeric)
    df['Fat_clean'] = df['Total Fat'].apply(clean_numeric)
    df['Calories_clean'] = pd.to_numeric(df['Calories'], errors='coerce')
    
    df_clean = df.dropna(subset=['Calories_clean'])
    
    # Features
    X = df_clean[['Protein_clean', 'Carbs_clean', 'Fat_clean']]
    y = df_clean['Calories_clean']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    
    # Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train
    rf = RandomForestRegressor(
        n_estimators=150, max_depth=15, min_samples_split=5,
        random_state=42, n_jobs=-1
    )
    rf.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf.predict(X_test_scaled)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    print(f"   [OK] R2: {r2:.2%} | RMSE: {rmse:.2f} calories")
    
    # Save
    with open(os.path.join(models_dir, 'calorie_predictor.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf, 'scaler': scaler, 'r2_score': r2, 'rmse': rmse
        }, f)
    
    results.append(('Calorie Predictor', r2, None))
    print("   Model saved!")
    
except Exception as e:
    print(f"   Error: {e}")

# ========================================================================
# 5. BODY TYPE-SPECIFIC RECOMMENDER
# ========================================================================
print("\n5. Training BODY TYPE-SPECIFIC RECOMMENDER...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean data
    df['Protein_clean'] = df['Protein'].apply(clean_numeric)
    df['Carbs_clean'] = df['Carbohydrates (Carbs)'].apply(clean_numeric)
    df['Fat_clean'] = df['Total Fat'].apply(clean_numeric)
    df['Calories_clean'] = pd.to_numeric(df['Calories'], errors='coerce').fillna(0)
    
    df_clean = df.dropna(subset=['Body Type'])
    
    # Encode body type
    le_body = LabelEncoder()
    df_clean['Body_Type_encoded'] = le_body.fit_transform(df_clean['Body Type'])
    
    # Features
    X = df_clean[['Protein_clean', 'Carbs_clean', 'Fat_clean', 'Calories_clean']]
    y = df_clean['Body_Type_encoded']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train
    rf = RandomForestClassifier(
        n_estimators=150, max_depth=12, min_samples_split=5,
        random_state=42, n_jobs=-1
    )
    rf.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    cv_scores = cross_val_score(rf, X_train_scaled, y_train, cv=5)
    
    print(f"   [OK] Accuracy: {accuracy:.2%} | CV: {cv_scores.mean():.2%}")
    print(f"   Body types: {list(le_body.classes_)}")
    
    # Save
    with open(os.path.join(models_dir, 'body_type_recommender.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf, 'scaler': scaler, 'label_encoder': le_body,
            'accuracy': accuracy, 'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Body Type Recommender', accuracy, cv_scores.mean()))
    print("   Model saved!")
    
except Exception as e:
    print(f"   Error: {e}")

# ========================================================================
# SUMMARY
# ========================================================================
print("\n" + "="*70)
print("TRAINING COMPLETE - SUMMARY")
print("="*70)

if results:
    print("\nModel Performance:")
    print("-" * 70)
    for name, score, cv_score in results:
        if cv_score:
            print(f"  {name:40s} | Score: {score:.2%} | CV: {cv_score:.2%}")
        else:
            print(f"  {name:40s} | Score: {score:.2%}")
    
    # Save summary
    with open(os.path.join(models_dir, 'training_summary.pkl'), 'wb') as f:
        pickle.dump({
            'training_date': datetime.now().isoformat(),
            'models_trained': len(results),
            'results': results
        }, f)
    
    print(f"\n[OK] {len(results)} models trained successfully!")
    print(f"[OK] Models saved in: {os.path.abspath(models_dir)}")
    print("\n" + "="*70)
    print("ALL MODELS READY FOR VITALIZEAI!")
    print("="*70)
    
    print("\nYour AI platform now has:")
    print("  1. Mood-based food recommendations")
    print("  2. Energy level prediction from meals")
    print("  3. Eating behavior classification")
    print("  4. Calorie prediction from macronutrients")
    print("  5. Body type-specific recommendations")
else:
    print("\nNo models trained. Check datasets.")


