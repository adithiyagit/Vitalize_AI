# 📥 Dataset Import Instructions

## You Have Downloaded the Datasets! 🎉

Now let's import them into VitalizeAI.

---

## 🗂️ **Step 1: Organize Your Files**

Place your downloaded datasets in this structure:

```
SEM4PROJECT/
└── data/
    ├── mood_food.csv           (Mood Food Recommender dataset)
    ├── nutrition_mood.csv      (Nutrition vs Weight Mood Energy dataset)
    └── food_images/            (Food-101 images - optional for now)
```

**Or just put all CSV files in the `data/` folder!**

---

## 🚀 **Step 2: Import Data**

### **Option A: Use Sample Data (Quick Start - 2 minutes)**

If you want to test the system immediately:

```bash
# This creates 60+ Indian foods, pricing, and all mappings
python manage.py create_sample_data

# Initialize ML models
python manage.py init_all_ml_models
```

✅ **This gives you a fully working system immediately!**

---

### **Option B: Import Your Kaggle Datasets**

I'll create custom import scripts once you tell me:

1. **File names** (what are the CSV files called?)
2. **Column names** (what columns do they have?)

For example, if your mood_food.csv has columns like:
- `mood`, `food_name`, `nutrient`, etc.

Just tell me and I'll create the perfect import command!

---

## 🎯 **Quick Test - See If It Works**

After running `create_sample_data`:

```bash
# Run server
python manage.py runserver

# Go to admin
http://localhost:8000/admin/

# Check:
✅ Meals → Foods (should see 60+ foods)
✅ Meals → Regional Cuisines (should see 5 cuisines)
✅ Affordability → Food Pricing (should see pricing data)
✅ Emotion Meals → Emotional Nutrient Mappings (should see mood-food data)
✅ Nutrition Coach → Coaching Tips (should see tips)
```

---

## 📊 **Tell Me Your Dataset Structure**

Share with me:

1. **Where are the files?** (in `data/` folder?)
2. **What are the file names?** (e.g., `mood_food_recommender.csv`)
3. **First few rows?** (just copy paste first 3 lines of the CSV)

Then I'll create custom import commands like:

```bash
python manage.py import_mood_food data/your_file.csv
python manage.py import_nutrition_data data/other_file.csv
```

---

## 🎊 **Meanwhile, Start Testing!**

You can use the sample data RIGHT NOW to test all features:

```bash
# Create sample data
python manage.py create_sample_data

# Initialize ML models
python manage.py init_all_ml_models

# Run server
python manage.py runserver

# Access everything:
http://localhost:8000/admin/
```

**All 8 advanced features will work with this sample data!** 🚀

Then we can import your Kaggle datasets to enhance it further.

**Tell me about your dataset files and I'll create custom import scripts!**

