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

# ============================================================================
# 1. MOOD FOOD RECOMMENDER - nutrition_labels.csv
# ============================================================================
print("\n1. Training EMOTION-BASED MEAL RECOMMENDER...")
print("-" * 70)

try:
    df_nutrition = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    print(f"   Dataset loaded: {len(df_nutrition)} rows")
    print(f"   Columns: {df_nutrition.columns.tolist()[:10]}...")
    
    # Create mood-based food recommendations
    # Use nutrient profiles to determine best foods for different moods
    if 'Protein(g)' in df_nutrition.columns and 'Carbohydrate(g)' in df_nutrition.columns:
        df_clean = df_nutrition.dropna(subset=['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)'])
        
        # Classify foods based on nutrient profiles
        def classify_mood_food(row):
            protein = row.get('Protein(g)', 0)
            carbs = row.get('Carbohydrate(g)', 0)
            fat = row.get('Total Fat(g)', 0)
            
            # High protein for energy/focus
            if protein > 15:
                return 'energetic'
            # High carbs for comfort/stress
            elif carbs > 30:
                return 'stressed'
            # Balanced for calm
            elif protein > 8 and carbs > 15:
                return 'calm'
            # Low calorie for sad/tired
            else:
                return 'tired'
        
        df_clean['recommended_mood'] = df_clean.apply(classify_mood_food, axis=1)
        
        # Prepare features
        feature_cols = ['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)']
        if 'Fiber' in df_clean.columns:
            feature_cols.append('Fiber')
        
        X = df_clean[feature_cols].fillna(0)
        y = df_clean['recommended_mood']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42, stratify=y
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train Random Forest
        rf_emotion = RandomForestClassifier(
            n_estimators=150,
            max_depth=12,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        rf_emotion.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = rf_emotion.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"   [OK] Model trained successfully!")
        print(f"   Accuracy: {accuracy:.2%}")
        print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
        
        # Cross-validation
        cv_scores = cross_val_score(rf_emotion, X_train_scaled, y_train, cv=5)
        print(f"   Cross-validation scores: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
        
        # Save model
        with open(os.path.join(models_dir, 'emotion_meal_recommender.pkl'), 'wb') as f:
            pickle.dump({
                'model': rf_emotion,
                'scaler': scaler,
                'feature_cols': feature_cols,
                'accuracy': accuracy,
                'cv_score': cv_scores.mean()
            }, f)
        
        results.append(('Emotion Meal Recommender', accuracy, cv_scores.mean()))
        print("   Model saved: ml_models/emotion_meal_recommender.pkl")
        
except Exception as e:
    print(f"   Error: {e}")

# ============================================================================
# 2. EATING BEHAVIOR CLASSIFIER - food_choices.csv
# ============================================================================
print("\n2. Training EATING BEHAVIOR CLASSIFIER...")
print("-" * 70)

try:
    df_choices = pd.read_csv('data/food_choices.csv', encoding='latin-1')
    print(f"   Dataset loaded: {len(df_choices)} rows")
    print(f"   Columns: {df_choices.columns.tolist()[:10]}...")
    
    # Extract eating behavior patterns
    behavior_features = []
    
    # Check for relevant columns
    if 'breakfast' in df_choices.columns:
        df_choices['breakfast_score'] = df_choices['breakfast'].notna().astype(int)
    else:
        df_choices['breakfast_score'] = 1
    
    if 'calories_day' in df_choices.columns:
        df_choices['calories_day'] = pd.to_numeric(df_choices['calories_day'], errors='coerce')
        df_choices['calorie_level'] = pd.cut(
            df_choices['calories_day'].fillna(2000), 
            bins=[0, 1500, 2500, 5000], 
            labels=['low', 'normal', 'high']
        )
    
    if 'fruit_day' in df_choices.columns:
        df_choices['fruit_score'] = pd.to_numeric(df_choices['fruit_day'], errors='coerce').fillna(2)
    else:
        df_choices['fruit_score'] = 2
    
    if 'veggies_day' in df_choices.columns:
        df_choices['veggie_score'] = pd.to_numeric(df_choices['veggies_day'], errors='coerce').fillna(2)
    else:
        df_choices['veggie_score'] = 2
    
    if 'exercise' in df_choices.columns:
        # Encode exercise as numeric
        df_choices['exercise_score'] = df_choices['exercise'].notna().astype(int) * 3
    else:
        df_choices['exercise_score'] = 2
    
    # Calculate eating behavior score
    df_choices['behavior_score'] = (
        df_choices['breakfast_score'] * 20 +
        df_choices['fruit_score'] * 10 +
        df_choices['veggie_score'] * 10 +
        df_choices['exercise_score'] * 10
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
    
    df_choices['behavior_class'] = df_choices['behavior_score'].apply(classify_behavior)
    
    # Prepare features
    feature_cols = ['breakfast_score', 'fruit_score', 'veggie_score', 'exercise_score']
    X = df_choices[feature_cols].fillna(2)
    y = df_choices['behavior_class']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    
    # Train Random Forest
    rf_behavior = RandomForestClassifier(
        n_estimators=150,
        max_depth=10,
        min_samples_split=4,
        random_state=42,
        n_jobs=-1
    )
    rf_behavior.fit(X_train, y_train)
    
    # Evaluate
    y_pred = rf_behavior.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"   ✓ Model trained successfully!")
    print(f"   Accuracy: {accuracy:.2%}")
    print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': feature_cols,
        'importance': rf_behavior.feature_importances_
    }).sort_values('importance', ascending=False)
    print("\n   Feature Importance:")
    for _, row in feature_importance.iterrows():
        print(f"     {row['feature']}: {row['importance']:.3f}")
    
    # Cross-validation
    cv_scores = cross_val_score(rf_behavior, X_train, y_train, cv=5)
    print(f"\n   Cross-validation scores: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")
    
    # Save model
    with open(os.path.join(models_dir, 'eating_behavior_classifier.pkl'), 'wb') as f:
        pickle.dump({
            'model': rf_behavior,
            'feature_cols': feature_cols,
            'accuracy': accuracy,
            'cv_score': cv_scores.mean(),
            'feature_importance': feature_importance.to_dict()
        }, f)
    
    results.append(('Eating Behavior Classifier', accuracy, cv_scores.mean()))
    print("   Model saved: ml_models/eating_behavior_classifier.pkl")
    
except Exception as e:
    print(f"   Error: {e}")

# ============================================================================
# 3. CALORIE PREDICTOR - nutrition_labels.csv
# ============================================================================
print("\n3. Training CALORIE & NUTRITION PREDICTOR...")
print("-" * 70)

try:
    df_nutrition = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Predict calories from macronutrients
    if 'Protein(g)' in df_nutrition.columns:
        df_clean = df_nutrition[['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)']].dropna()
        
        # Calculate actual calories (4 cal/g protein, 4 cal/g carbs, 9 cal/g fat)
        df_clean['calculated_calories'] = (
            df_clean['Protein(g)'] * 4 +
            df_clean['Carbohydrate(g)'] * 4 +
            df_clean['Total Fat(g)'] * 9
        )
        
        X = df_clean[['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)']]
        y = df_clean['calculated_calories']
        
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
        print(f"   R² Score: {r2:.2%}")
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

# ============================================================================
# 4. DIET PREFERENCE CLASSIFIER - food_choices.csv
# ============================================================================
print("\n4. Training DIET PREFERENCE CLASSIFIER...")
print("-" * 70)

try:
    df_choices = pd.read_csv('data/food_choices.csv', encoding='latin-1')
    
    # Create features from food preferences
    features = []
    
    if 'fav_cuisine' in df_choices.columns:
        df_choices['cuisine_encoded'] = LabelEncoder().fit_transform(
            df_choices['fav_cuisine'].fillna('other')
        )
        features.append('cuisine_encoded')
    
    if 'comfort_food' in df_choices.columns:
        df_choices['comfort_encoded'] = LabelEncoder().fit_transform(
            df_choices['comfort_food'].fillna('none')
        )
        features.append('comfort_encoded')
    
    if 'nutritional_check' in df_choices.columns:
        df_choices['nutrition_aware'] = df_choices['nutritional_check'].notna().astype(int)
        features.append('nutrition_aware')
    
    if 'exercise' in df_choices.columns:
        df_choices['active'] = df_choices['exercise'].notna().astype(int)
        features.append('active')
    
    # Target: ideal diet type
    if 'ideal_diet' in df_choices.columns and len(features) > 0:
        df_clean = df_choices[features + ['ideal_diet']].dropna()
        
        X = df_clean[features]
        y = LabelEncoder().fit_transform(df_clean['ideal_diet'])
        
        if len(X) >= 50:  # Need minimum samples
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.25, random_state=42
            )
            
            # Train Random Forest
            rf_diet = RandomForestClassifier(
                n_estimators=100,
                max_depth=8,
                random_state=42,
                n_jobs=-1
            )
            rf_diet.fit(X_train, y_train)
            
            # Evaluate
            y_pred = rf_diet.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            
            print(f"   [OK] Model trained successfully!")
            print(f"   Accuracy: {accuracy:.2%}")
            print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
            
            # Save model
            with open(os.path.join(models_dir, 'diet_preference_classifier.pkl'), 'wb') as f:
                pickle.dump({
                    'model': rf_diet,
                    'features': features,
                    'accuracy': accuracy
                }, f)
            
            results.append(('Diet Preference Classifier', accuracy, None))
            print("   Model saved: ml_models/diet_preference_classifier.pkl")
        else:
            print("   Insufficient data samples. Skipping...")
    else:
        print("   Required columns not found. Skipping...")
        
except Exception as e:
    print(f"   Error: {e}")

# ============================================================================
# 5. NUTRITION QUALITY SCORER - nutrition_labels.csv
# ============================================================================
print("\n5. Training NUTRITION QUALITY SCORER...")
print("-" * 70)

try:
    df_nutrition = pd.read_csv('data/nutrition_labels.csv', encoding='latin-1')
    
    # Calculate nutrition quality score
    if 'Protein(g)' in df_nutrition.columns:
        df_clean = df_nutrition[
            ['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)', 'Sodium']
        ].dropna()
        
        # Quality score based on WHO/USDA guidelines
        def calculate_quality_score(row):
            score = 50  # Start at 50
            
            # Protein (good)
            if row['Protein(g)'] > 10:
                score += 20
            elif row['Protein(g)'] > 5:
                score += 10
            
            # Sodium (bad if high)
            if row['Sodium'] < 200:
                score += 15
            elif row['Sodium'] > 500:
                score -= 15
            
            # Fat ratio
            if row['Total Fat(g)'] < 10:
                score += 10
            elif row['Total Fat(g)'] > 30:
                score -= 10
            
            # Carbs (moderate)
            if 20 < row['Carbohydrate(g)'] < 50:
                score += 5
            
            return max(0, min(100, score))  # Clamp between 0-100
        
        df_clean['quality_score'] = df_clean.apply(calculate_quality_score, axis=1)
        
        X = df_clean[['Protein(g)', 'Carbohydrate(g)', 'Total Fat(g)', 'Sodium']]
        y = df_clean['quality_score']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train Random Forest Regressor
        rf_quality = RandomForestRegressor(
            n_estimators=150,
            max_depth=12,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1
        )
        rf_quality.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = rf_quality.predict(X_test_scaled)
        r2 = r2_score(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        
        print(f"   [OK] Model trained successfully!")
        print(f"   R² Score: {r2:.2%}")
        print(f"   RMSE: {rmse:.2f} quality points")
        print(f"   Training samples: {len(X_train)}, Test samples: {len(X_test)}")
        
        # Save model
        with open(os.path.join(models_dir, 'nutrition_quality_scorer.pkl'), 'wb') as f:
            pickle.dump({
                'model': rf_quality,
                'scaler': scaler,
                'r2_score': r2,
                'rmse': rmse
            }, f)
        
        results.append(('Nutrition Quality Scorer', r2, None))
        print("   Model saved: ml_models/nutrition_quality_scorer.pkl")
        
except Exception as e:
    print(f"   Error: {e}")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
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
print("  1. Emotion-based meal recommendations")
print("  2. Eating behavior analysis and classification")
print("  3. Calorie prediction from macronutrients")
print("  4. Diet preference personalization")
print("  5. Food nutrition quality scoring")

