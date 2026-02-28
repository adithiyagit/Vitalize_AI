from transformers import pipeline
from PIL import Image
import os

def test_model():
    print("Testing model download and loading...")
    try:
        # Use a model fine-tuned on Food-101
        classifier = pipeline("image-classification", model="nateraw/food")
        print("Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

if __name__ == "__main__":
    test_model()
