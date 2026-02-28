
import os
import django
from django.conf import settings
from PIL import Image
import sys

# Configure Django settings manually since we are running a standalone script
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutrilogic.settings')
django.setup()

from food_recognition.ml_recognizer import FoodRecognitionEngine

def test_engine():
    print("Initializing FoodRecognitionEngine...")
    engine = FoodRecognitionEngine()
    
    # Create a dummy image
    img_path = 'test_image.jpg'
    image = Image.new('RGB', (224, 224), color = 'red')
    image.save(img_path)
    print(f"Created temporary test image: {img_path}")
    
    try:
        print("Running recognition...")
        food_name, confidence, top_3 = engine.recognize_food(img_path)
        
        print("\n--- Recognition Results ---")
        print(f"Predicted Food: {food_name}")
        print(f"Confidence: {confidence}%")
        print("Top 3 Predictions:")
        for pred in top_3:
            print(f"  - {pred['name']}: {pred['confidence']}%")
            
        print("\n✅ Engine test PASSED!")
        
    except Exception as e:
        print(f"\n❌ Engine test FAILED: {e}")
        import traceback
        traceback.print_exc()
    finally:
        if os.path.exists(img_path):
            os.remove(img_path)
            print("Cleaned up test image.")

if __name__ == "__main__":
    test_engine()
