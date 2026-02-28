# 📊 VitalizeAI - Required Datasets from Kaggle

## Datasets Needed for Full Functionality

---

## 🍽️ **1. Comprehensive Indian Food Dataset** (PRIORITY 1)

### **What to Search on Kaggle:**
- "Indian Food Nutrition Dataset"
- "Indian Food Composition"
- "Nutritional Value of Indian Foods"

### **Required Columns:**
- Food Name
- Category (Grains, Proteins, Vegetables, Fruits, Dairy, etc.)
- Calories (per 100g)
- Protein (g per 100g)
- Carbohydrates (g per 100g)
- Fats (g per 100g)
- Fiber (g per 100g)
- Sodium (mg per 100g) - **IMPORTANT for disease prevention**
- Potassium (mg per 100g)
- Iron (mg per 100g)
- Calcium (mg per 100g)
- Vitamin A, C, D, B6, B12 (if available)

### **Recommended Kaggle Datasets:**
1. **"Indian Food 101"** by Nehaprabhavalkar
   - Link: https://www.kaggle.com/datasets/nehaprabhavalkar/indian-food-101

2. **"Indian Food Nutrition"** 
   - Search: "indian food calories protein"

3. **USDA/IFCT Food Composition Database**
   - Search: "food composition database india"

### **Minimum Required:** 500+ foods

---

## 💰 **2. Food Pricing Dataset (India)** (PRIORITY 2)

### **What to Search:**
- "India Food Prices"
- "Grocery Prices India"
- "Vegetable Prices India"
- "Food Market Prices"

### **Required Columns:**
- Food/Item Name
- Price (INR per kg or per unit)
- Region/State
- Market Type (Wholesale/Retail)
- Date

### **Recommended:**
1. **"Food Prices India"** - Government data
2. **"Consumer Price Index Food"**
3. **"Agricultural Market Prices India"**

### **Alternative:** 
If not available, I can help you create a CSV template with estimated prices for common Indian foods.

---

## 😊 **3. Mood-Food Correlation Data** (PRIORITY 3)

### **What to Search:**
- "Mental Health Diet Dataset"
- "Food Mood Correlation"
- "Nutrition Mental Health"
- "Depression Diet Study"

### **Required Data:**
- Mood states
- Recommended nutrients
- Scientific studies linking mood to nutrients

### **Recommended:**
1. **"Mental Health and Nutrition"** datasets
2. **"Depression and Diet Study"**

### **Alternative:**
If not available, I've already implemented science-backed mood-nutrient mappings in the code. We can use that.

---

## 🏥 **4. Health Risk Factors Dataset** (PRIORITY 3)

### **What to Search:**
- "Diabetes Risk Factors Dataset"
- "Heart Disease Prediction Dataset"
- "Obesity Risk Factors"
- "Health Indicators Dataset"

### **Required Columns:**
- Age
- BMI
- Blood Pressure
- Glucose Levels
- Cholesterol
- Diet Patterns
- Physical Activity
- Disease Outcome (Yes/No)

### **Recommended:**
1. **"Diabetes Dataset"** - Very common on Kaggle
2. **"Heart Disease UCI"**
3. **"Obesity Prediction Dataset"**

### **Purpose:**
Train ML models for disease risk prediction with better accuracy.

---

## 🍳 **5. Recipe/Meal Composition Dataset** (OPTIONAL)

### **What to Search:**
- "Indian Recipes Dataset"
- "Food Recipes with Nutrition"
- "Recipe Ingredients Dataset"

### **Required:**
- Recipe Name
- Ingredients
- Quantities
- Total Nutritional Value
- Cuisine Type
- Meal Type (Breakfast/Lunch/Dinner)

### **Recommended:**
1. **"Indian Food Recipes"**
2. **"Recipe Dataset with Nutritional Info"**

---

## 📊 **Dataset Format Recommendations**

### **Preferred Format:**
- CSV files (easiest to import)
- Excel (.xlsx) also works

### **Encoding:**
- UTF-8 (to handle Indian language food names properly)

---

## 📥 **How to Download from Kaggle**

```bash
# 1. Install Kaggle CLI
pip install kaggle

# 2. Get Kaggle API credentials
# Go to: https://www.kaggle.com/settings/account
# Click "Create New API Token"
# Download kaggle.json

# 3. Place kaggle.json in:
# Windows: C:\Users\<YourUsername>\.kaggle\
# Linux/Mac: ~/.kaggle/

# 4. Download dataset
kaggle datasets download -d <dataset-name>

# Example:
kaggle datasets download -d nehaprabhavalkar/indian-food-101
```

---

## 🎯 **What I'll Create For You**

If you can't find suitable datasets, I'll create:

1. **Sample Food Database CSV** (100+ foods with complete nutrition)
2. **Regional Pricing Template** (for 8 regions)
3. **Mood-Nutrient Mapping CSV** (science-backed)
4. **Sample Recipe Database**
5. **Django Management Commands** to load all data

---

## 📋 **Minimum Required for Full Functionality**

### **MUST HAVE:**
1. ✅ **Food Nutrition Dataset** (500+ foods)
   - Calories, Protein, Carbs, Fats, Fiber
   - Categories

### **HIGHLY RECOMMENDED:**
2. ✅ **Food Pricing** (even basic estimates)
   - Price per kg for common foods

### **NICE TO HAVE:**
3. ⚠️ Mood-Food data (we have built-in mappings)
4. ⚠️ Health risk data (for ML training)
5. ⚠️ Recipe database

---

## 🚀 **Once You Get Datasets**

### **Step 1: Share with me**
- Upload CSV files or provide Kaggle links

### **Step 2: I'll create:**
- Django management commands to import data
- Data cleaning scripts
- Database population scripts

### **Step 3: Run:**
```bash
python manage.py load_food_data food_dataset.csv
python manage.py load_pricing_data pricing_dataset.csv
python manage.py init_ml_models
```

---

## 💡 **Quick Start Option**

If you want to start NOW without waiting for datasets:

I can create a **starter dataset** with:
- 200 common Indian foods
- Basic nutritional info
- Estimated pricing
- Ready to import

**Would you like me to create this starter dataset?**

---

## 📞 **Dataset Help**

**Recommended Kaggle Searches:**

1. Search: **"indian food nutrition"**
   - Sort by: Most Downloads
   - Look for: CSV format with calorie, protein, carb data

2. Search: **"food prices india"**
   - Government agricultural data is best
   - Market price datasets

3. Search: **"diabetes dataset"** OR **"heart disease dataset"**
   - For training disease prediction models

---

## ✅ **Checklist**

Before you search, note down what you need:

- [ ] Food names (Indian foods preferred)
- [ ] Calories per 100g
- [ ] Protein, Carbs, Fats per 100g
- [ ] Fiber content
- [ ] Micronutrients (Sodium, Iron, Calcium)
- [ ] Food categories
- [ ] Pricing information (if available)

---

**Once you have the datasets, share them with me and I'll:**
1. Create import scripts
2. Populate your database
3. Initialize all ML models
4. Make VitalizeAI fully functional!

**Priority: Get a good Indian Food Nutrition dataset first!** 🎯

