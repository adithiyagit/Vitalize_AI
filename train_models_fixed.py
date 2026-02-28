"""
Train and Test All ML Models for VitalizeAI using Real Datasets
Uses Random Forest Classifier for optimal performance
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, r2_score, mean_squared_error
import pickle
import os
from datetime import datetime

print("="*70)
print("VITALIZEAI - ML MODEL TRAINING WITH REAL DATASETS")
print("="*70)

# Create models directory
models_dir = 'ml_models'
if not os.path.exists(models_dir):
    os.makedirs(models_dir)

# Store results
results = []

# ========================================================================
# 1. MOOD-BASED FOOD RECOMMENDER - nutrition_labels.csv
# ========================================================================
print("\n1. Training MOOD-BASED FOOD RECOMMENDER...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    print(f"   Dataset loaded: {len(df)} rows")
    print(f"   Columns: {df.columns.tolist()}")
    
    # Clean and prepare data
    df_clean = df.dropna(subset=['Mood', 'Protein', 'Carbohydrates (Carbs)', 'Total Fat'])
    
    # Encode mood categories
    le_mood = LabelEncoder()
    df_clean['Mood_encoded'] = le_mood.fit_transform(df_clean['Mood'])
    
    # Prepare features (nutrients)
    X = df_clean[['Protein', 'Carbohydrates (Carbs)', 'Total Fat', 'Total Sugars']].fillna(0)
    y = df_clean['Mood_encoded']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest
    rf_mood = RandomForestClassifier(
        n_estimators=150,
        max_depth=12,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    rf_mood.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf_mood.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"   [OK] Model trained successfully!")
    print(f"   Accuracy: {accuracy:.2%}")
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    print(f"   Mood categories: {list(le_mood.classes_)}")
    
    # Cross-validation
    cv_scores = cross_val_score(rf_mood, X_train_scaled, y_train, cv=5)
    print(f"   Cross-validation: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
    
    # Feature importance
    feature_names = ['Protein', 'Carbs', 'Fat', 'Sugars']
    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': rf_mood.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\n   Feature Importance:")
    for _, row in importance_df.iterrows():
        print(f"     {row['feature']}: {row['importance']:.3f}")
    
    # Save model
    with open(os.path.join(models_dir, 'mood_food_recommender.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf_mood,
            'scaler': scaler,
            'label_encoder': le_mood,
            'feature_names': feature_names,
            'accuracy': accuracy,
            'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Mood-Based Food Recommender', accuracy, cv_scores.mean()))
    print("   Model saved: ml_models/mood_food_recommender.pkl")
    
except Exception as e:
    print(f"   Error: {e}")
    import traceback
    traceback.print_exc()

# ========================================================================
# 2. ENERGY LEVEL PREDICTOR - nutrition_labels.csv
# ========================================================================
print("\n2. Training ENERGY LEVEL PREDICTOR...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean data
    df_clean = df.dropna(subset=['Energy', 'Protein', 'Carbohydrates (Carbs)', 'Total Fat'])
    
    # Encode energy levels
    le_energy = LabelEncoder()
    df_clean['Energy_encoded'] = le_energy.fit_transform(df_clean['Energy'])
    
    # Prepare features
    X = df_clean[['Protein', 'Carbohydrates (Carbs)', 'Total Fat', 'Calories']].fillna(0)
    y = df_clean['Energy_encoded']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest
    rf_energy = RandomForestClassifier(
        n_estimators=150,
        max_depth=10,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    rf_energy.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf_energy.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"   [OK] Model trained successfully!")
    print(f"   Accuracy: {accuracy:.2%}")
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    print(f"   Energy levels: {list(le_energy.classes_)}")
    
    # Cross-validation
    cv_scores = cross_val_score(rf_energy, X_train_scaled, y_train, cv=5)
    print(f"   Cross-validation: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
    
    # Save model
    with open(os.path.join(models_dir, 'energy_level_predictor.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf_energy,
            'scaler': scaler,
            'label_encoder': le_energy,
            'accuracy': accuracy,
            'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Energy Level Predictor', accuracy, cv_scores.mean()))
    print("   Model saved: ml_models/energy_level_predictor.pkl")
    
except Exception as e:
    print(f"   Error: {e}")
    import traceback
    traceback.print_exc()

# ========================================================================
# 3. EATING BEHAVIOR CLASSIFIER - food_choices.csv
# ========================================================================
print("\n3. Training EATING BEHAVIOR CLASSIFIER...")
print("-" * 70)

try:
    df = pd.read_csv('data/food_choices.csv', encoding='latin-1')
    print(f"   Dataset loaded: {len(df)} rows")
    
    # Create behavior features
    df['fruit_score'] = pd.to_numeric(df['fruit_day'], errors='coerce').fillna(2)
    df['veggie_score'] = pd.to_numeric(df['veggies_day'], errors='coerce').fillna(2)
    df['calories_score'] = pd.to_numeric(df['calories_day'], errors='coerce').fillna(2000) / 500
    
    # Calculate behavior score
    df['behavior_score'] = (
        df['fruit_score'] * 20 +
        df['veggie_score'] * 20 +
        df['calories_score'] * 10
    )
    
    # Classify behavior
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
    
    # Prepare features
    X = df[['fruit_score', 'veggie_score', 'calories_score']].fillna(2)
    y = df['behavior_class']
    
    # Remove any NaN values
    mask = ~(X.isna().any(axis=1) | y.isna())
    X = X[mask]
    y = y[mask]
    
    if len(X) >= 50:
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42, stratify=y
        )
        
        # Train Random Forest
        rf_behavior = RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=4,
            random_state=42,
            n_jobs=-1
        )
        rf_behavior.fit(X_train, y_train)
        
        # Evaluate
        y_pred = rf_behavior.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"   [OK] Model trained successfully!")
        print(f"   Accuracy: {accuracy:.2%}")
        print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
        
        # Cross-validation
        cv_scores = cross_val_score(rf_behavior, X_train, y_train, cv=5)
        print(f"   Cross-validation: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
        
        # Save model
        with open(os.path.join(models_dir, 'behavior_classifier.pkl'), 'wb') as f:
            pickle.dump({
                'model': rf_behavior,
                'accuracy': accuracy,
                'cv_score': cv_scores.mean()
            }, f)
        
        results.append(('Eating Behavior Classifier', accuracy, cv_scores.mean()))
        print("   Model saved: ml_models/behavior_classifier.pkl")
    else:
        print("   Insufficient data. Skipping...")
    
except Exception as e:
    print(f"   Error: {e}")
    import traceback
    traceback.print_exc()

# ========================================================================
# 4. CALORIE PREDICTOR - nutrition_labels.csv
# ========================================================================
print("\n4. Training CALORIE PREDICTOR...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean data
    df_clean = df.dropna(subset=['Calories', 'Protein', 'Carbohydrates (Carbs)', 'Total Fat'])
    
    # Prepare features
    X = df_clean[['Protein', 'Carbohydrates (Carbs)', 'Total Fat']]
    y = df_clean['Calories']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest Regressor
    rf_calorie = RandomForestRegressor(
        n_estimators=150,
        max_depth=15,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    rf_calorie.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf_calorie.predict(X_test_scaled)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    print(f"   [OK] Model trained successfully!")
    print(f"   R2 Score: {r2:.2%}")
    print(f"   RMSE: {rmse:.2f} calories")
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    
    # Save model
    with open(os.path.join(models_dir, 'calorie_predictor.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf_calorie,
            'scaler': scaler,
            'r2_score': r2,
            'rmse': rmse
        }, f)
    
    results.append(('Calorie Predictor', r2, None))
    print("   Model saved: ml_models/calorie_predictor.pkl")
    
except Exception as e:
    print(f"   Error: {e}")
    import traceback
    traceback.print_exc()

# ========================================================================
# 5. BODY TYPE-SPECIFIC RECOMMENDER - nutrition_labels.csv
# ========================================================================
print("\n5. Training BODY TYPE-SPECIFIC RECOMMENDER...")
print("-" * 70)

try:
    df = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Clean data
    df_clean = df.dropna(subset=['Body Type', 'Protein', 'Carbohydrates (Carbs)', 'Total Fat'])
    
    # Encode body type
    le_body = LabelEncoder()
    df_clean['Body_Type_encoded'] = le_body.fit_transform(df_clean['Body Type'])
    
    # Prepare features
    X = df_clean[['Protein', 'Carbohydrates (Carbs)', 'Total Fat', 'Calories']].fillna(0)
    y = df_clean['Body_Type_encoded']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest
    rf_body = RandomForestClassifier(
        n_estimators=150,
        max_depth=12,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    rf_body.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = rf_body.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"   [OK] Model trained successfully!")
    print(f"   Accuracy: {accuracy:.2%}")
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    print(f"   Body types: {list(le_body.classes_)}")
    
    # Cross-validation
    cv_scores = cross_val_score(rf_body, X_train_scaled, y_train, cv=5)
    print(f"   Cross-validation: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
    
    # Save model
    with open(os.path.join(models_dir, 'body_type_recommender.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf_body,
            'scaler': scaler,
            'label_encoder': le_body,
            'accuracy': accuracy,
            'cv_score': cv_scores.mean()
        }, f)
    
    results.append(('Body Type Recommender', accuracy, cv_scores.mean()))
    print("   Model saved: ml_models/body_type_recommender.pkl")
    
except Exception as e:
    print(f"   Error: {e}")
    import traceback
    traceback.print_exc()

# ========================================================================
# FINAL SUMMARY
# ========================================================================
print("\n" + "="*70)
print("TRAINING COMPLETE - SUMMARY")
print("="*70)

if results:
    print("\nModel Performance Summary:")
    print("-" * 70)
    for name, score, cv_score in results:
        if cv_score:
            print(f"  {name:40s} | Score: {score:.2%} | CV: {cv_score:.2%}")
        else:
            print(f"  {name:40s} | Score: {score:.2%}")
    
    # Save summary
    summary = {
        'training_date': datetime.now().isoformat(),
        'models_trained': len(results),
        'results': results
    }
    
    with open(os.path.join(models_dir, 'training_summary.pkl'), 'wb') as f:
        pickle.dump(summary, f)
    
    print(f"\n[OK] {len(results)} models trained and saved successfully!")
    print(f"[OK] Models directory: {os.path.abspath(models_dir)}")
    print("\n" + "="*70)
    print("ALL MODELS READY FOR VITALIZEAI!")
    print("="*70)
else:
    print("\nNo models were trained. Please check your datasets.")

print("\nYour VitalizeAI platform can now use these trained models for:")
print("  1. Mood-based food recommendations")
print("  2. Energy level prediction from meals")
print("  3. Eating behavior classification")
print("  4. Calorie prediction from macronutrients")
print("  5. Body type-specific recommendations")


