"""
VitalizeAI - Import All Downloaded Datasets
Automatically imports all your Kaggle datasets
"""
import os
import csv
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutrilogic.settings')
django.setup()

from django.contrib.auth import get_user_model
from emotion_meals.models import (
    MoodEntry, EmotionalNutrientMapping, 
    MoodFoodCorrelation, MoodPattern
)
from behavior_analysis.models import EatingPattern, BehaviorInsight
from meals.models import Food, FoodCategory
from affordability.models import FoodPricing
from health.models import HealthTrend

User = get_user_model()

def get_or_create_demo_user():
    """Get or create demo user for imported data"""
    user, created = User.objects.get_or_create(
        username='demo_user',
        defaults={
            'email': 'demo@vitalizeai.com',
            'first_name': 'Demo',
            'last_name': 'User',
        }
    )
    if created:
        user.set_password('demo123')
        user.save()
    return user


def import_nutrition_labels(file_path):
    """Import nutrition_labels.csv - has Mood & Energy data!"""
    print(f"\n[1/3] Importing nutrition_labels.csv...")
    
    if not os.path.exists(file_path):
        print(f"   [!] File not found: {file_path}")
        return 0
    
    user = get_or_create_demo_user()
    count = 0
    
    mood_map = {
        'Happy': 'happy',
        'Sad': 'sad',
        'Anxious': 'anxious',
        'Stressed': 'stressed',
        'Tired': 'tired',
        'Energetic': 'energetic',
        'Calm': 'calm',
        'Angry': 'angry',
        'Neutral': 'neutral',
    }
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    # Get mood and energy
                    mood_raw = row.get('Mood', 'Neutral').strip()
                    mood = mood_map.get(mood_raw, 'neutral')
                    
                    energy_raw = row.get('Energy', '5')
                    try:
                        energy = float(energy_raw)
                    except (ValueError, TypeError):
                        energy = 5.0
                    
                    # Create mood entry (energy_level is 1-5 scale)
                    energy_scaled = max(1, min(5, int(energy / 2))) if energy > 5 else max(1, min(5, int(energy)))
                    
                    MoodEntry.objects.create(
                        user=user,
                        mood=mood,  # Changed from mood_category
                        energy_level=energy_scaled,  # 1-5 scale
                        stress_level=3,  # Default
                        notes='Imported from nutrition_labels dataset'  # Changed from context_notes
                    )
                    
                    count += 1
                    
                    if count % 100 == 0:
                        print(f"   [+] Imported {count} mood entries...")
                
                except Exception as e:
                    continue
        
        print(f"   [DONE] Imported {count} mood entries from nutrition_labels.csv")
        
        # Create mood patterns
        print(f"   [+] Analyzing mood patterns...")
        from django.db.models import Count, Avg
        
        mood_stats = MoodEntry.objects.filter(user=user).values('mood').annotate(  # Changed from mood_category
            count=Count('id'),
            avg_energy=Avg('energy_level')
        )
        
        for stat in mood_stats:
            MoodPattern.objects.get_or_create(
                user=user,
                pattern_type='imported_data',  # Changed to descriptive string
                defaults={
                    'frequency': f"{stat['count']} times",  # Changed to string format
                    'confidence_score': 0.8,
                    'description': f'{stat["mood"]} mood occurs {stat["count"]} times with avg energy {stat["avg_energy"]:.1f}/5',  # Changed from /10 to /5
                }
            )
        
        print(f"   [DONE] Created {len(mood_stats)} mood patterns")
        return count
        
    except Exception as e:
        print(f"   [ERROR] {str(e)}")
        return 0


def import_food_choices(file_path):
    """Import food_choices.csv - has eating behavior data!"""
    print(f"\n[2/3] Importing food_choices.csv...")
    
    if not os.path.exists(file_path):
        print(f"   [!] File not found: {file_path}")
        return 0
    
    user = get_or_create_demo_user()
    count = 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Detect eating patterns
            breakfast_choices = []
            calorie_patterns = []
            
            for row in reader:
                try:
                    # Get breakfast choice
                    breakfast = row.get('breakfast', '').strip()
                    if breakfast:
                        breakfast_choices.append(breakfast)
                    
                    # Get calorie data
                    calories_day = row.get('calories_day', '0')
                    try:
                        cal = float(calories_day)
                        calorie_patterns.append(cal)
                    except (ValueError, TypeError):
                        pass
                    
                    count += 1
                    
                except Exception as e:
                    continue
            
            print(f"   [+] Analyzed {count} eating behavior records")
            
            # Create eating pattern insights
            if breakfast_choices:
                from collections import Counter
                import django.utils.timezone
                
                breakfast_freq = Counter(breakfast_choices)
                
                # Create an eating pattern record for today
                today = django.utils.timezone.now().date()
                pattern, created = EatingPattern.objects.get_or_create(
                    user=user,
                    date=today,
                    defaults={
                        'meal_count': 3,  # Default
                        'breakfast_skipped': False,  # They have breakfast data
                        'overall_diversity_score': min(len(breakfast_freq) * 20, 100),  # Simple diversity calc
                        'repetitive_foods': [choice for choice, _ in breakfast_freq.most_common(5)],
                    }
                )
                
                print(f"   [DONE] Created eating pattern for {today}")
            
            # Create calorie behavior insights
            if calorie_patterns:
                avg_cal = sum(calorie_patterns) / len(calorie_patterns)
                
                # Determine insight type and severity based on average calories
                if avg_cal < 1200:
                    insight_type = 'nutrient_gap'
                    severity = 'high'
                    rec = 'Consider increasing calorie intake for better energy levels'
                elif avg_cal > 2500:
                    insight_type = 'irregular_timing'
                    severity = 'medium'
                    rec = 'Monitor portion sizes and meal timing'
                else:
                    insight_type = 'nutrient_gap'
                    severity = 'low'
                    rec = 'Calorie intake is within healthy range'
                
                BehaviorInsight.objects.create(
                    user=user,
                    insight_type=insight_type,  # Must be from INSIGHT_TYPES choices
                    severity=severity,  # Must be from SEVERITY_LEVELS choices
                    title='Average Daily Calorie Intake',
                    description=f'Average: {avg_cal:.0f} calories/day from {len(calorie_patterns)} records',
                    recommendation=rec,  # Required field
                    confidence_score=0.9,
                )
                
                print(f"   [DONE] Created behavior insight (avg: {avg_cal:.0f} cal/day)")
            
            return count
        
    except Exception as e:
        print(f"   [ERROR] {str(e)}")
        return 0


def import_nutrition_data(file_path):
    """Import nutrition.csv - comprehensive nutrition data!"""
    print(f"\n[3/3] Importing nutrition.csv...")
    
    if not os.path.exists(file_path):
        print(f"   [!] File not found: {file_path}")
        return 0
    
    count = 0
    
    try:
        # Get or create default category
        default_category, _ = FoodCategory.objects.get_or_create(
            name='General',
            defaults={'description': 'General food items'}
        )
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    dish_name = row.get('Dish Name', '').strip()
                    if not dish_name:
                        continue
                    
                    # Get nutrition data
                    calories = float(row.get('Calories', 0) or 0)
                    protein = float(row.get('Protein', 0) or 0)
                    carbs = float(row.get('Carbohydrates', 0) or 0)
                    fat = float(row.get('Fat', 0) or 0)
                    
                    # Create or update food
                    food, created = Food.objects.get_or_create(
                        name=dish_name,
                        defaults={
                            'category': default_category,
                            'calories': calories,
                            'protein': protein,
                            'carbs': carbs,
                            'fat': fat,
                        }
                    )
                    
                    if created:
                        count += 1
                        
                        if count % 50 == 0:
                            print(f"   [+] Imported {count} foods...")
                
                except Exception as e:
                    continue
            
            print(f"   [DONE] Imported {count} foods from nutrition.csv")
            return count
        
    except Exception as e:
        print(f"   [ERROR] {str(e)}")
        return 0


def main():
    print("=" * 60)
    print("VitalizeAI - Dataset Importer")
    print("=" * 60)
    
    # Define file paths
    datasets = [
        ('data/nutrition_labels.csv', import_nutrition_labels),
        ('data/food_choices.csv', import_food_choices),
        ('data/nutrition.csv', import_nutrition_data),
    ]
    
    total_imported = 0
    
    for file_path, import_func in datasets:
        if os.path.exists(file_path):
            result = import_func(file_path)
            total_imported += result
        else:
            # Try Downloads folder
            alt_path = file_path.replace('data/', 'C:/Users/T470S/Downloads/')
            if os.path.exists(alt_path):
                print(f"   [INFO] Using file from Downloads: {alt_path}")
                result = import_func(alt_path)
                total_imported += result
            else:
                print(f"\n   [!] File not found: {file_path}")
                print(f"       Please move it to the data/ folder")
    
    print("\n" + "=" * 60)
    print(f"Import Complete! Total records: {total_imported}")
    print("=" * 60)
    
    print("\n[Next Steps:]")
    print("1. python manage.py create_sample_data     # Add sample data")
    print("2. python manage.py init_all_ml_models     # Train ML models")
    print("3. python manage.py runserver              # Start server")
    print("\n")


if __name__ == '__main__':
    main()

