#!/usr/bin/env python3
"""
Test specific plant leaf image
"""

import requests
import json

BASE_URL = "https://leaf-doctor-17.preview.emergentagent.com/api"

def test_single_image(image_path):
    """Test a single image"""
    print(f"Testing image: {image_path}")
    
    try:
        with open(image_path, 'rb') as f:
            files = {'image': (image_path, f, 'image/jpeg')}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=60)
            
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        return response.status_code, data
        
    except Exception as e:
        print(f"Error: {e}")
        return None, None

if __name__ == "__main__":
    test_single_image("plant_leaf.jpg")