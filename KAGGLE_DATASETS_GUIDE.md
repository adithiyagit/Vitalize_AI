# 📥 Kaggle Datasets - Download & Import Guide

## Datasets for VitalizeAI

---

## 📊 **Required Datasets**

### **1. Mood Food Recommender**
- **Search:** "Mood Food Recommender" on Kaggle
- **Likely URL:** https://www.kaggle.com/datasets/[username]/mood-food-recommender
- **Used For:** Emotion-based meal recommendations
- **What to download:** CSV with mood-food mappings

### **2. Nutrition vs Weight Mood Energy Dataset**
- **Search:** "Nutrition Weight Mood Energy" on Kaggle
- **Used For:** Health metrics, mood correlation
- **What to download:** CSV with nutrition and mood data

### **3. Food Images (Food-101)**
- **URL:** https://www.kaggle.com/datasets/dansbecker/food-101
- **Used For:** Food image recognition (future feature)
- **What to download:** Images dataset (optional for now)

---

## 🚀 **Quick Download Instructions**

### **Method 1: Kaggle Website (Easiest)**

1. **Go to Kaggle:**
   ```
   https://www.kaggle.com/
   ```

2. **Sign in/Create account** (free)

3. **Search for each dataset:**
   - "Mood Food Recommender"
   - "Nutrition Weight Mood Energy"
   - "Food-101"

4. **Click "Download"** button on each dataset page

5. **Extract ZIP files** to:
   ```
   C:\Users\T470S\Desktop\SEM4PROJECT\data\
   ```

### **Method 2: Kaggle API (Advanced)**

```bash
# 1. Install Kaggle CLI
pip install kaggle

# 2. Get API token
# Go to: https://www.kaggle.com/settings/account
# Click "Create New API Token"
# Download kaggle.json

# 3. Place kaggle.json in:
# Windows: C:\Users\T470S\.kaggle\kaggle.json

# 4. Download datasets
kaggle datasets download -d [dataset-name]

# Example:
# kaggle datasets download -d dansbecker/food-101
```

---

## 📁 **Where to Place Downloaded Files**

Create this folder structure:

```
SEM4PROJECT/
└── data/
    ├── mood_food/
    │   └── [mood food CSV files here]
    ├── nutrition_mood/
    │   └── [nutrition mood CSV files here]
    └── food_images/
        └── [food-101 images here] (optional)
```

---

## 🔄 **After Downloading**

Once you have the CSV files, run:

```bash
# Import mood-food data
python manage.py import_mood_food data/mood_food/dataset.csv

# Import nutrition-mood data  
python manage.py import_nutrition_mood data/nutrition_mood/dataset.csv

# Initialize affordability data
python manage.py init_affordability_data

# Initialize all ML models
python manage.py init_all_ml_models
```

---

## ⚠️ **Can't Find Exact Datasets?**

If you can't find the exact datasets, I've created:
- ✅ Fallback with sample data
- ✅ Alternative dataset suggestions
- ✅ Data generation scripts

Just run:
```bash
python manage.py create_sample_data
```

This will populate your database with realistic sample data!

---

## 📞 **Next Steps**

1. Download the 3 datasets from Kaggle
2. Place in `data/` folder
3. Tell me the CSV file names
4. I'll create custom import scripts for your specific files
5. Run import commands
6. Database populated! ✅

**Or use the sample data generator I'm creating now!**

