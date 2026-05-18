#!/usr/bin/env python3
"""
Test synthetic leaf image
"""

import requests
import json

BASE_URL = "https://leaf-doctor-17.preview.emergentagent.com/api"

def test_synthetic_image():
    """Test synthetic leaf image"""
    print("Testing synthetic leaf image...")
    
    try:
        with open("synthetic_leaf.jpg", 'rb') as f:
            files = {'image': ("synthetic_leaf.jpg", f, 'image/jpeg')}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=60)
            
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        return response.status_code, data
        
    except Exception as e:
        print(f"Error: {e}")
        return None, None

if __name__ == "__main__":
    test_synthetic_image()