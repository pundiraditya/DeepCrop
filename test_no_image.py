#!/usr/bin/env python3
"""
Test no image case specifically
"""

import requests
import json

BASE_URL = "https://leaf-doctor-17.preview.emergentagent.com/api"

def test_no_image():
    """Test no image provided"""
    print("Testing no image provided...")
    
    # Test with empty files
    try:
        response = requests.post(f"{BASE_URL}/predict", files={}, timeout=30)
        print(f"Empty files - Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
    except Exception as e:
        print(f"Empty files error: {e}")
    
    # Test with no files at all
    try:
        response = requests.post(f"{BASE_URL}/predict", timeout=30)
        print(f"No files - Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
    except Exception as e:
        print(f"No files error: {e}")
    
    # Test with empty form data
    try:
        response = requests.post(f"{BASE_URL}/predict", data={}, timeout=30)
        print(f"Empty data - Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
    except Exception as e:
        print(f"Empty data error: {e}")

if __name__ == "__main__":
    test_no_image()