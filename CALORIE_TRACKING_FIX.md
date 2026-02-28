# Dashboard Calorie Tracking - Fixed

## Problem
The dashboard was showing literal template variables like `{{ calorie_target }}` instead of actual values.

## Root Causes Fixed

### 1. Wrong Data Source
**Before:** Dashboard was trying to get calories from `MealPlan` objects (which were empty)
**After:** Now correctly fetches from `MealLog` objects (from Food Recognition feature)

### 2. Template Syntax Error
**Before:** Template variable was split across multiple lines, breaking Django's parser
```html
{{ today_calories }} <span>/ {{
    calorie_target }}</span>
```
**After:** Fixed to single line
```html
{{ today_calories }} <span>/ {{ calorie_target }}</span>
```

### 3. Import Organization
**Before:** Imports were scattered inside the function
**After:** All imports moved to top of file (Python best practice)

## Changes Made

### File: `dashboard/views.py`
- Added `MealLog` import from `food_recognition.models`
- Added `datetime` import
- Changed calorie calculation to use `MealLog.objects.filter()` for today's meals
- Calculates: `sum(meal.actual_calories for meal in todays_meals)`
- Auto-fetches `calorie_target` from `request.user.profile.daily_calorie_target`
- Defaults to 2000 calories if profile not set

### File: `dashboard/templates/dashboard/dashboard_home.html`
- Fixed template variable syntax (removed line break)

## How It Works Now

1. **Calorie Tracking:**
   - When you scan/upload food via Food Recognition → Log it → Creates `MealLog` entry
   - Dashboard reads all `MealLog` entries from today
   - Sums up `actual_calories` from each meal
   - Displays: `[today's total] / [your profile target]`

2. **Auto-Fetch from Profile:**
   - Reads `daily_calorie_target` from your User Profile
   - If not set in profile → defaults to 2000 calories
   - To set your target: Go to Profile → Edit → Set daily calorie target

3. **Progress Bar:**
   - Shows percentage: `(today_calories / calorie_target) * 100`
   - Caps at 100% for display purposes

## Testing Instructions

1. **Restart Django Server** (if running):
   ```bash
   # Stop current server (Ctrl+C)
   python manage.py runserver
   ```

2. **Clear Browser Cache:**
   - Hard refresh: `Ctrl + Shift + R` (Windows/Linux) or `Cmd + Shift + R` (Mac)
   - Or clear cache in browser settings

3. **Test the Feature:**
   - Navigate to main dashboard
   - Should see: `0 / 2000` (or your profile's calorie target)
   - Upload a food image via Food Recognition
   - Log the meal
   - Return to dashboard → calories should update!

4. **Set Your Calorie Target:**
   - Go to your Profile page
   - Edit profile
   - Fill in: age, gender, height, weight, activity level, goal
   - Save → `daily_calorie_target` will be auto-calculated
   - Dashboard will now show your personalized target

## Expected Display

```
Calories Today
450 / 2000
[Progress bar at 22%]
```

## Notes
- The CSS lint errors in the template are false positives (CSS linter detecting Django tags)
- They won't affect functionality
- The feature is now fully functional and auto-fetches from your profile!
