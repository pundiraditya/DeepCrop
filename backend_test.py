#!/usr/bin/env python3
"""
DeepCrop Backend API Testing Script
Tests all backend endpoints with real data
"""

import requests
import json
import os
import base64
from io import BytesIO
from PIL import Image
import tempfile

# Base URL from environment
BASE_URL = "https://leaf-doctor-17.preview.emergentagent.com/api"

def download_image(url, filename):
    """Download image from URL and save locally"""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        with open(filename, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Downloaded image: {filename}")
        return True
    except Exception as e:
        print(f"❌ Failed to download {url}: {e}")
        return False

def create_text_file(filename):
    """Create a text file for invalid file type testing"""
    with open(filename, 'w') as f:
        f.write("This is not an image file")
    print(f"✅ Created text file: {filename}")

def test_health_endpoint():
    """Test GET /api/health"""
    print("\n🔍 Testing Health Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            if data.get('status') == 'ok':
                print("✅ Health endpoint working correctly")
                return True
            else:
                print("❌ Health endpoint returned unexpected status")
                return False
        else:
            print(f"❌ Health endpoint failed with status {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Health endpoint error: {e}")
        return False

def test_predict_endpoint():
    """Test POST /api/predict with different image types"""
    print("\n🔍 Testing Predict Endpoint...")
    
    # Create synthetic test images
    create_synthetic_leaf_image()
    create_synthetic_car_image()
    create_text_file("test_file.txt")
    
    plant_image = "synthetic_leaf.jpg"
    car_image = "synthetic_car.jpg"
    text_file = "test_file.txt"
    
    results = []
    
    # Test 1: Valid plant leaf image
    print("\n📋 Test 1: Valid plant leaf image")
    try:
        with open(plant_image, 'rb') as f:
            files = {'image': (plant_image, f, 'image/jpeg')}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=60)
            
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success') and data.get('valid'):
            result = data.get('result', {})
            required_fields = ['label', 'confidence', 'cause', 'treatment', 'prevention']
            if all(field in result for field in required_fields):
                print("✅ Valid plant leaf test passed")
                results.append(True)
            else:
                print(f"❌ Missing required fields in result: {required_fields}")
                results.append(False)
        else:
            print("❌ Valid plant leaf test failed")
            results.append(False)
            
    except Exception as e:
        print(f"❌ Valid plant leaf test error: {e}")
        results.append(False)
    
    # Test 2: Non-leaf image (car)
    print("\n📋 Test 2: Non-leaf image (car)")
    try:
        with open(car_image, 'rb') as f:
            files = {'image': (car_image, f, 'image/jpeg')}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=60)
            
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 422 and not data.get('success') and not data.get('valid'):
            print("✅ Non-leaf image test passed")
            results.append(True)
        else:
            print("❌ Non-leaf image test failed - should return 422 with success=false, valid=false")
            results.append(False)
            
    except Exception as e:
        print(f"❌ Non-leaf image test error: {e}")
        results.append(False)
    
    # Test 3: Invalid file type (text file)
    print("\n📋 Test 3: Invalid file type (text file)")
    try:
        with open(text_file, 'rb') as f:
            files = {'image': (text_file, f, 'text/plain')}
            response = requests.post(f"{BASE_URL}/predict", files=files, timeout=30)
            
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 400 and 'error' in data:
            print("✅ Invalid file type test passed")
            results.append(True)
        else:
            print("❌ Invalid file type test failed - should return 400 with error")
            results.append(False)
            
    except Exception as e:
        print(f"❌ Invalid file type test error: {e}")
        results.append(False)
    
    # Test 4: No image provided
    print("\n📋 Test 4: No image provided")
    try:
        response = requests.post(f"{BASE_URL}/predict", files={}, timeout=30)
        
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 400 and 'error' in data:
            print("✅ No image test passed")
            results.append(True)
        else:
            print("❌ No image test failed - should return 400 with error")
            results.append(False)
            
    except Exception as e:
        print(f"❌ No image test error: {e}")
        results.append(False)
    
    # Cleanup
    for file in [plant_image, car_image, text_file]:
        try:
            os.remove(file)
        except:
            pass
    
    return all(results)

def create_synthetic_leaf_image():
    """Create a synthetic leaf image for testing"""
    try:
        from PIL import Image, ImageDraw
        
        width, height = 400, 300
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw a simple leaf shape
        draw.ellipse([50, 50, 350, 250], fill='green', outline='darkgreen', width=3)
        draw.line([200, 50, 200, 250], fill='darkgreen', width=5)
        
        # Side veins
        for i in range(5):
            y = 80 + i * 30
            draw.line([200, y, 150 - i*10, y + 20], fill='darkgreen', width=2)
            draw.line([200, y, 250 + i*10, y + 20], fill='darkgreen', width=2)
        
        # Add some brown spots to simulate disease
        draw.ellipse([120, 100, 140, 120], fill='brown')
        draw.ellipse([250, 150, 280, 170], fill='brown')
        draw.ellipse([180, 180, 200, 200], fill='brown')
        
        img.save('synthetic_leaf.jpg', 'JPEG')
        print("✅ Created synthetic leaf image")
        return True
    except Exception as e:
        print(f"❌ Failed to create synthetic leaf image: {e}")
        return False

def create_synthetic_car_image():
    """Create a synthetic car image for testing"""
    try:
        from PIL import Image, ImageDraw
        
        width, height = 400, 300
        img = Image.new('RGB', (width, height), color='lightblue')
        draw = ImageDraw.Draw(img)
        
        # Draw a simple car shape
        # Car body
        draw.rectangle([50, 150, 350, 220], fill='red', outline='darkred', width=3)
        # Car roof
        draw.rectangle([100, 100, 300, 150], fill='red', outline='darkred', width=3)
        # Wheels
        draw.ellipse([80, 200, 120, 240], fill='black')
        draw.ellipse([280, 200, 320, 240], fill='black')
        # Windows
        draw.rectangle([110, 110, 190, 140], fill='lightblue')
        draw.rectangle([210, 110, 290, 140], fill='lightblue')
        
        img.save('synthetic_car.jpg', 'JPEG')
        print("✅ Created synthetic car image")
        return True
    except Exception as e:
        print(f"❌ Failed to create synthetic car image: {e}")
        return False

def test_save_result_endpoint():
    """Test POST /api/save-result"""
    print("\n🔍 Testing Save Result Endpoint...")
    
    test_result = {
        "result": {
            "label": "Tomato Late Blight",
            "confidence": "High",
            "cause": "Fungal infection caused by Phytophthora infestans",
            "treatment": "Apply copper-based fungicide and remove affected leaves",
            "prevention": "Ensure good air circulation and avoid overhead watering"
        },
        "imageName": "test_tomato_leaf.jpg",
        "imageSize": 245760
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/save-result",
            json=test_result,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success') and 'id' in data:
            print("✅ Save result test passed")
            return data.get('id')  # Return ID for cleanup
        else:
            print("❌ Save result test failed")
            return None
            
    except Exception as e:
        print(f"❌ Save result test error: {e}")
        return None

def test_get_history_endpoint():
    """Test GET /api/history"""
    print("\n🔍 Testing Get History Endpoint...")
    
    try:
        response = requests.get(f"{BASE_URL}/history", timeout=30)
        
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success'):
            if 'data' in data and 'pagination' in data:
                print("✅ Get history test passed")
                return True
            else:
                print("❌ Get history test failed - missing data or pagination")
                return False
        else:
            print("❌ Get history test failed")
            return False
            
    except Exception as e:
        print(f"❌ Get history test error: {e}")
        return False

def test_delete_history_endpoint(test_id=None):
    """Test DELETE /api/history"""
    print("\n🔍 Testing Delete History Endpoint...")
    
    results = []
    
    # Test 1: Delete specific record (if we have an ID)
    if test_id:
        print(f"\n📋 Test 1: Delete specific record (ID: {test_id})")
        try:
            response = requests.delete(f"{BASE_URL}/history?id={test_id}", timeout=30)
            
            print(f"Status Code: {response.status_code}")
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            if response.status_code == 200 and data.get('success'):
                print("✅ Delete specific record test passed")
                results.append(True)
            else:
                print("❌ Delete specific record test failed")
                results.append(False)
                
        except Exception as e:
            print(f"❌ Delete specific record test error: {e}")
            results.append(False)
    
    # Test 2: Delete all records
    print("\n📋 Test 2: Delete all records")
    try:
        response = requests.delete(f"{BASE_URL}/history", timeout=30)
        
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success'):
            print("✅ Delete all records test passed")
            results.append(True)
        else:
            print("❌ Delete all records test failed")
            results.append(False)
            
    except Exception as e:
        print(f"❌ Delete all records test error: {e}")
        results.append(False)
    
    return all(results)

def main():
    """Run all backend tests"""
    print("🚀 Starting DeepCrop Backend API Tests")
    print(f"Base URL: {BASE_URL}")
    
    test_results = {}
    
    # Test all endpoints
    test_results['health'] = test_health_endpoint()
    test_results['predict'] = test_predict_endpoint()
    
    # Save a test result and get its ID for deletion test
    saved_id = test_save_result_endpoint()
    test_results['save_result'] = saved_id is not None
    
    test_results['get_history'] = test_get_history_endpoint()
    test_results['delete_history'] = test_delete_history_endpoint(saved_id)
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    for test_name, result in test_results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name.upper().replace('_', ' ')}: {status}")
    
    total_tests = len(test_results)
    passed_tests = sum(test_results.values())
    
    print(f"\nOverall: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("🎉 All backend tests passed!")
        return True
    else:
        print("⚠️  Some backend tests failed!")
        return False

if __name__ == "__main__":
    main()