# 🚀 VitalizeAI - Complete Setup & Initialization Guide

## 📋 Prerequisites

Before setting up VitalizeAI, ensure you have:

1. **Python 3.8 or higher**
   ```bash
   python --version
   ```

2. **pip (Python package manager)**
   ```bash
   pip --version
   ```

3. **Tesseract OCR** (for grocery receipt scanning)
   - **Windows:** Download from [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
   - **Linux:** `sudo apt-get install tesseract-ocr`
   - **macOS:** `brew install tesseract`

4. **Git** (optional, for version control)

---

## 🔧 Installation Steps

### Step 1: Virtual Environment (Recommended)

```bash
# Navigate to project directory
cd C:\Users\T470S\Desktop\SEM4PROJECT

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# If you get SSL errors on Windows, try:
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Step 3: Download NLTK Data (for Chatbot)

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Step 4: Environment Variables

Create a `.env` file in the project root (optional but recommended):

```env
# Email settings
EMAIL_HOST_PASSWORD=your_app_password_here

# Razorpay (for premium features)
RAZORPAY_KEY_ID=your_key_here
RAZORPAY_KEY_SECRET=your_secret_here

# Security
SECRET_KEY=your_secret_key_here

# Debug (set to False in production)
DEBUG=True
```

### Step 5: Database Migrations

```bash
# Create migration files (already done, but in case of changes)
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

### Step 6: Create Superuser

```bash
python manage.py createsuperuser

# Follow prompts to create admin account
# Username: admin
# Email: your_email@example.com
# Password: (choose a strong password)
```

### Step 7: Load Initial Data (Optional)

If you have fixture files:

```bash
python manage.py loaddata initial_foods.json
python manage.py loaddata regional_cuisines.json
python manage.py loaddata coaching_tips.json
```

---

## 🤖 ML Model Initialization

### Initialize Food Substitution Engine

Create a management command file:

**File:** `food_substitution/management/commands/init_substitution_engine.py`

```python
from django.core.management.base import BaseCommand
from food_substitution.engine import FoodSubstitutionEngine

class Command(BaseCommand):
    help = 'Initialize food substitution engine with nutrient vectors'

    def handle(self, *args, **options):
        engine = FoodSubstitutionEngine()
        
        self.stdout.write('Building nutrient vectors...')
        count = engine.build_nutrient_vectors()
        self.stdout.write(self.style.SUCCESS(f'Created {count} nutrient vectors'))
        
        self.stdout.write('Calculating food similarities...')
        similarity_count = engine.calculate_food_similarities()
        self.stdout.write(self.style.SUCCESS(f'Computed {similarity_count} similarity pairs'))
```

Run it:

```bash
python manage.py init_substitution_engine
```

### Initialize Affordability Scores

Create a management command:

**File:** `affordability/management/commands/init_affordability.py`

```python
from django.core.management.base import BaseCommand
from meals.models import Food
from affordability.calculator import AffordabilityCalculator

class Command(BaseCommand):
    help = 'Calculate affordability scores for all foods'

    def handle(self, *args, **options):
        calculator = AffordabilityCalculator(region='metro')
        foods = Food.objects.all()
        
        self.stdout.write(f'Calculating affordability for {foods.count()} foods...')
        
        for food in foods:
            calculator.calculate_food_affordability(food)
            self.stdout.write(f'  Processed: {food.name}')
        
        self.stdout.write(self.style.SUCCESS('Affordability calculation complete!'))
```

Run it:

```bash
python manage.py init_affordability
```

### Initialize Emotional Nutrient Mappings

Create a management command:

**File:** `emotion_meals/management/commands/init_emotion_mappings.py`

```python
from django.core.management.base import BaseCommand
from emotion_meals.models import EmotionalNutrientMapping

class Command(BaseCommand):
    help = 'Initialize emotional nutrient mappings'

    def handle(self, *args, **options):
        mappings = [
            {
                'mood_state': 'stressed',
                'nutrient_name': 'Magnesium',
                'scientific_rationale': 'Magnesium helps regulate cortisol and stress response',
                'recommended_daily_amount': '400mg',
                'efficacy_score': 0.85
            },
            {
                'mood_state': 'stressed',
                'nutrient_name': 'Vitamin B6',
                'scientific_rationale': 'B6 supports neurotransmitter production',
                'recommended_daily_amount': '1.3mg',
                'efficacy_score': 0.80
            },
            {
                'mood_state': 'sad',
                'nutrient_name': 'Tryptophan',
                'scientific_rationale': 'Precursor to serotonin production',
                'recommended_daily_amount': '1000mg',
                'efficacy_score': 0.90
            },
            {
                'mood_state': 'tired',
                'nutrient_name': 'Iron',
                'scientific_rationale': 'Essential for oxygen transport and energy',
                'recommended_daily_amount': '18mg',
                'efficacy_score': 0.88
            },
        ]
        
        for mapping in mappings:
            EmotionalNutrientMapping.objects.get_or_create(
                mood_state=mapping['mood_state'],
                nutrient_name=mapping['nutrient_name'],
                defaults=mapping
            )
        
        self.stdout.write(self.style.SUCCESS('Emotion-nutrient mappings initialized!'))
```

Run it:

```bash
python manage.py init_emotion_mappings
```

---

## 🎨 Collect Static Files

```bash
python manage.py collectstatic --noinput
```

---

## 🏃 Run Development Server

```bash
python manage.py runserver
```

Access the application:
- **Main App:** http://localhost:8000/
- **Admin Panel:** http://localhost:8000/admin/

---

## 📊 Initial Data Setup (via Admin)

### 1. Add Food Categories

1. Go to Admin → Meals → Food Categories
2. Add categories:
   - Grains & Cereals
   - Proteins
   - Vegetables
   - Fruits
   - Dairy
   - Legumes
   - Nuts & Seeds

### 2. Add Foods

Add foods with complete nutritional information:
- Name
- Category
- Calories (per 100g)
- Protein (g)
- Carbs (g)
- Fats (g)
- Fiber (g)

### 3. Add Regional Cuisines

1. Go to Admin → Meals → Regional Cuisines
2. Add:
   - North Indian (region: north_indian)
   - South Indian (region: south_indian)
   - Coastal (region: coastal)

### 4. Add Food Pricing

1. Go to Admin → Affordability → Food Pricing
2. Add regional pricing for each food

### 5. Add Coaching Tips

1. Go to Admin → Nutrition Coach → Coaching Tips
2. Add tips in categories:
   - nutrition
   - meal_planning
   - weight_loss
   - muscle_gain

---

## 🧪 Testing Features

### Test Behavior Analysis

```python
from behavior_analysis.analyzer import BehaviorAnalyzer
from django.contrib.auth.models import User

user = User.objects.get(username='testuser')
analyzer = BehaviorAnalyzer(user)

# Analyze daily pattern
pattern = analyzer.analyze_daily_pattern()

# Detect patterns
insights = analyzer.detect_patterns_last_n_days(7)

# Generate weekly report
report = analyzer.generate_weekly_report()
```

### Test Emotion Recommendations

```python
from emotion_meals.recommender import EmotionMealEngine
from emotion_meals.models import MoodEntry

user = User.objects.get(username='testuser')
engine = EmotionMealEngine(user)

# Create mood entry
mood = MoodEntry.objects.create(
    user=user,
    mood='stressed',
    energy_level=2,
    stress_level=4
)

# Get recommendations
recommendation = engine.recommend_for_mood(mood)
```

### Test Food Substitution

```python
from food_substitution.engine import FoodSubstitutionEngine
from meals.models import Food

engine = FoodSubstitutionEngine()
original_food = Food.objects.get(name='Chicken Breast')

# Find substitutes
substitutes = engine.find_substitutes(original_food, max_results=5)
```

### Test Chatbot

```python
from nutrition_coach.chatbot import NutritionChatbot

user = User.objects.get(username='testuser')
bot = NutritionChatbot(user)

# Start session
session = bot.start_session()

# Process message
response = bot.process_message("What should I eat for breakfast under 500 calories?")
```

### Test Disease Prevention

```python
from health.prevention_advisor import DiseasePreventionAdvisor

user = User.objects.get(username='testuser')
advisor = DiseasePreventionAdvisor(user)

# Assess long-term risk
assessment = advisor.assess_long_term_risk('diabetes', '5_years', days_of_data=90)

# Calculate health score
health_score = advisor.calculate_health_score()
```

---

## 📱 Feature Access URLs

Once running, access features at:

- **Home:** `/`
- **Dashboard:** `/dashboard/`
- **Meals:** `/meals/`
- **Health Predictions:** `/health/`
- **Behavior Analysis:** `/behavior/` (needs URL config)
- **Emotion Tracker:** `/emotions/` (needs URL config)
- **Budget Planner:** `/affordability/` (needs URL config)
- **Grocery Scanner:** `/grocery/` (needs URL config)
- **Food Substitution:** `/substitution/` (needs URL config)
- **AI Coach:** `/coach/` (needs URL config)

---

## 🔍 Troubleshooting

### Issue: Import Errors

```bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Issue: Migration Conflicts

```bash
# Reset migrations (CAUTION: loses data)
python manage.py migrate --fake
python manage.py migrate
```

### Issue: Static Files Not Loading

```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Tesseract Not Found

```bash
# Add to PATH or specify in settings.py
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

---

## 📈 Performance Optimization

### For Production:

1. **Use PostgreSQL instead of SQLite**
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'vitalizeai_db',
           'USER': 'your_user',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

2. **Enable Caching**
   ```python
   CACHES = {
       'default': {
           'BACKEND': 'django.core.cache.backends.redis.RedisCache',
           'LOCATION': 'redis://127.0.0.1:6379/1',
       }
   }
   ```

3. **Use Gunicorn**
   ```bash
   gunicorn nutrilogic.wsgi:application --bind 0.0.0.0:8000
   ```

---

## 🎯 Next Steps

1. **Populate Database:** Add more foods, recipes, and regional data
2. **Customize Templates:** Brand the UI with VitalizeAI theme
3. **Train ML Models:** Gather user data to improve predictions
4. **API Development:** Create REST API endpoints
5. **Mobile App:** Develop React Native/Flutter app
6. **Cloud Deployment:** Deploy on AWS/Heroku/DigitalOcean

---

## 📞 Support

For issues or questions:
- **Email:** nutrilogic79@gmail.com
- **Documentation:** VITALIZEAI_README.md

---

**Happy Coding! Build something amazing! 🚀**

