"""
Quick Dataset Checker for VitalizeAI
Run this to see what datasets you have and how to import them
"""
import os
import csv
import sys

def check_datasets():
    print("=" * 60)
    print("VitalizeAI Dataset Checker")
    print("=" * 60)
    
    # Common locations to check
    check_locations = [
        'data',
        'C:/Users/T470S/Downloads',
        'C:/Users/T470S/Desktop',
        'C:/Users/T470S/Documents',
        '.',
    ]
    
    csv_files = []
    
    for location in check_locations:
        if os.path.exists(location):
            print(f"\n[Checking: {location}]")
            try:
                for item in os.listdir(location):
                    full_path = os.path.join(location, item)
                    
                    # Check for CSV files
                    if item.endswith('.csv'):
                        csv_files.append(full_path)
                        print(f"   [+] Found: {item}")
                        
                        # Try to read first few lines
                        try:
                            with open(full_path, 'r', encoding='utf-8') as f:
                                reader = csv.DictReader(f)
                                if reader.fieldnames:
                                    cols = ', '.join(reader.fieldnames[:5])
                                    if len(reader.fieldnames) > 5:
                                        cols += "..."
                                    print(f"      Columns: {cols}")
                        except Exception as e:
                            print(f"      [!] Could not read: {e}")
            except PermissionError:
                print(f"   [X] No access")
    
    print("\n" + "=" * 60)
    print(f"\nFound {len(csv_files)} CSV files total")
    
    if csv_files:
        print("\n[How to Import:]")
        print("\n1. Move your CSV files to the data/ folder:")
        for i, csv_file in enumerate(csv_files[:5], 1):
            filename = os.path.basename(csv_file)
            print(f"   {i}. {filename}")
        
        print("\n2. Run import commands:")
        print("   python manage.py import_mood_food data/mood_food.csv")
        print("   python manage.py import_nutrition_mood data/nutrition_mood.csv")
        
        print("\n3. Or use sample data first:")
        print("   python manage.py create_sample_data")
    else:
        print("\n[!] No CSV files found!")
        print("\n[What to do:]")
        print("   1. Download the Kaggle datasets")
        print("   2. Place them in the 'data' folder")
        print("   3. Run this script again")
        print("\n   OR use sample data:")
        print("   python manage.py create_sample_data")
    
    print("\n" + "=" * 60)

if __name__ == '__main__':
    check_datasets()

