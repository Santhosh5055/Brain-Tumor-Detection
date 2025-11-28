"""
Test script to demonstrate Brain Tumor Detection
Tests on sample images from the Testing directory
"""
import cv2 as cv
from predictTumor import predictTumor
import os

print("=" * 60)
print("BRAIN TUMOR DETECTION - TEST RESULTS")
print("=" * 60)

# Test images
test_cases = [
    ("Testing/no_tumor/image(1).jpg", "No Tumor Expected"),
    ("Testing/glioma_tumor/image(1).jpg", "Glioma Tumor Expected"),
    ("Testing/meningioma_tumor/image(1).jpg", "Meningioma Tumor Expected"),
    ("Testing/pituitary_tumor/image(1).jpg", "Pituitary Tumor Expected"),
]

for img_path, expected in test_cases:
    print(f"\n{'-' * 60}")
    print(f"Testing: {img_path}")
    print(f"Expected: {expected}")
    
    if os.path.exists(img_path):
        # Load image
        image = cv.imread(img_path)
        
        if image is not None:
            # Get prediction
            result = predictTumor(image)
            prediction_value = float(result[0][0])
            
            # Interpret result
            if prediction_value > 0.5:
                status = "TUMOR DETECTED"
                confidence = prediction_value * 100
            else:
                status = "NO TUMOR"
                confidence = (1 - prediction_value) * 100
            
            print(f"Prediction Score: {prediction_value:.6f}")
            print(f"Result: {status}")
            print(f"Confidence: {confidence:.2f}%")
        else:
            print("ERROR: Could not load image")
    else:
        print("ERROR: File not found")

print("\n" + "=" * 60)
print("TESTING COMPLETE")
print("=" * 60)
print("\nNOTE: The GUI application is running in the background.")
print("You can test interactively by:")
print("1. Click 'Browse' to select an MRI image")
print("2. Select 'Detect Tumor' option")
print("3. Or select 'View Tumor Region' to see segmented tumor area")
print("=" * 60)
