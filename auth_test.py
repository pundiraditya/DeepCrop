#!/usr/bin/env python3
"""
DeepCrop Auth Backend API Testing Script
Tests all auth endpoints: register, login, me
"""

import requests
import json
import sys
import os
from datetime import datetime

# Get base URL from environment
BASE_URL = "https://leaf-doctor-17.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

def print_test_result(test_name, success, details=""):
    """Print formatted test results"""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} {test_name}")
    if details:
        print(f"    {details}")
    print()

def test_register_valid():
    """Test POST /api/register with valid data"""
    print("🧪 Testing POST /api/register with valid data...")
    
    try:
        payload = {
            "fullName": "John Doe",
            "email": "john@test.com",
            "password": "password123",
            "confirmPassword": "password123"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 201:
            data = response.json()
            if (data.get("success") and 
                data.get("token") and 
                data.get("user") and
                data["user"].get("id") and
                data["user"].get("fullName") == "John Doe" and
                data["user"].get("email") == "john@test.com" and
                data["user"].get("createdAt") and
                "password" not in data["user"]):
                print_test_result("Register with valid data", True, 
                    f"User created successfully. Token: {data['token'][:20]}...")
                return data["token"], data["user"]
            else:
                print_test_result("Register with valid data", False, 
                    f"Invalid response structure: {data}")
                return None, None
        else:
            print_test_result("Register with valid data", False, 
                f"Status: {response.status_code}, Response: {response.text}")
            return None, None
            
    except Exception as e:
        print_test_result("Register with valid data", False, f"Exception: {str(e)}")
        return None, None

def test_register_duplicate_email():
    """Test POST /api/register with duplicate email"""
    print("🧪 Testing POST /api/register with duplicate email...")
    
    try:
        payload = {
            "fullName": "Jane Doe",
            "email": "john@test.com",  # Same email as previous test
            "password": "password456",
            "confirmPassword": "password456"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 409:
            data = response.json()
            if "email already exists" in data.get("error", "").lower():
                print_test_result("Register with duplicate email", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Register with duplicate email", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Register with duplicate email", False, 
                f"Expected 409, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Register with duplicate email", False, f"Exception: {str(e)}")
        return False

def test_register_password_mismatch():
    """Test POST /api/register with password mismatch"""
    print("🧪 Testing POST /api/register with password mismatch...")
    
    try:
        payload = {
            "fullName": "Jane Smith",
            "email": "jane@test.com",
            "password": "abc123",
            "confirmPassword": "different"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 400:
            data = response.json()
            if "passwords do not match" in data.get("error", "").lower():
                print_test_result("Register with password mismatch", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Register with password mismatch", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Register with password mismatch", False, 
                f"Expected 400, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Register with password mismatch", False, f"Exception: {str(e)}")
        return False

def test_register_invalid_email():
    """Test POST /api/register with invalid email"""
    print("🧪 Testing POST /api/register with invalid email...")
    
    try:
        payload = {
            "fullName": "Test User",
            "email": "invalid-email",
            "password": "password123",
            "confirmPassword": "password123"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 400:
            data = response.json()
            if "valid email" in data.get("error", "").lower():
                print_test_result("Register with invalid email", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Register with invalid email", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Register with invalid email", False, 
                f"Expected 400, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Register with invalid email", False, f"Exception: {str(e)}")
        return False

def test_register_short_password():
    """Test POST /api/register with short password"""
    print("🧪 Testing POST /api/register with short password...")
    
    try:
        payload = {
            "fullName": "Test User",
            "email": "test@short.com",
            "password": "123",  # Less than 6 characters
            "confirmPassword": "123"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 400:
            data = response.json()
            if "at least 6 characters" in data.get("error", "").lower():
                print_test_result("Register with short password", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Register with short password", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Register with short password", False, 
                f"Expected 400, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Register with short password", False, f"Exception: {str(e)}")
        return False

def test_register_missing_fullname():
    """Test POST /api/register with missing fullName"""
    print("🧪 Testing POST /api/register with missing fullName...")
    
    try:
        payload = {
            "email": "test@missing.com",
            "password": "password123",
            "confirmPassword": "password123"
        }
        
        response = requests.post(f"{API_BASE}/register", json=payload, timeout=30)
        
        if response.status_code == 400:
            data = response.json()
            if "full name" in data.get("error", "").lower():
                print_test_result("Register with missing fullName", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Register with missing fullName", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Register with missing fullName", False, 
                f"Expected 400, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Register with missing fullName", False, f"Exception: {str(e)}")
        return False

def test_login_valid(email="john@test.com", password="password123"):
    """Test POST /api/login with valid credentials"""
    print("🧪 Testing POST /api/login with valid credentials...")
    
    try:
        payload = {
            "email": email,
            "password": password
        }
        
        response = requests.post(f"{API_BASE}/login", json=payload, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if (data.get("success") and 
                data.get("token") and 
                data.get("user") and
                data["user"].get("email") == email and
                "password" not in data["user"]):
                print_test_result("Login with valid credentials", True, 
                    f"Login successful. Token: {data['token'][:20]}...")
                return data["token"], data["user"]
            else:
                print_test_result("Login with valid credentials", False, 
                    f"Invalid response structure: {data}")
                return None, None
        else:
            print_test_result("Login with valid credentials", False, 
                f"Status: {response.status_code}, Response: {response.text}")
            return None, None
            
    except Exception as e:
        print_test_result("Login with valid credentials", False, f"Exception: {str(e)}")
        return None, None

def test_login_wrong_password():
    """Test POST /api/login with wrong password"""
    print("🧪 Testing POST /api/login with wrong password...")
    
    try:
        payload = {
            "email": "john@test.com",
            "password": "wrongpassword"
        }
        
        response = requests.post(f"{API_BASE}/login", json=payload, timeout=30)
        
        if response.status_code == 401:
            data = response.json()
            if "invalid email or password" in data.get("error", "").lower():
                print_test_result("Login with wrong password", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Login with wrong password", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Login with wrong password", False, 
                f"Expected 401, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Login with wrong password", False, f"Exception: {str(e)}")
        return False

def test_login_nonexistent_email():
    """Test POST /api/login with non-existent email"""
    print("🧪 Testing POST /api/login with non-existent email...")
    
    try:
        payload = {
            "email": "nonexistent@test.com",
            "password": "password123"
        }
        
        response = requests.post(f"{API_BASE}/login", json=payload, timeout=30)
        
        if response.status_code == 401:
            data = response.json()
            if "invalid email or password" in data.get("error", "").lower():
                print_test_result("Login with non-existent email", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Login with non-existent email", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Login with non-existent email", False, 
                f"Expected 401, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Login with non-existent email", False, f"Exception: {str(e)}")
        return False

def test_login_missing_password():
    """Test POST /api/login with missing password"""
    print("🧪 Testing POST /api/login with missing password...")
    
    try:
        payload = {
            "email": "john@test.com"
        }
        
        response = requests.post(f"{API_BASE}/login", json=payload, timeout=30)
        
        if response.status_code == 400:
            data = response.json()
            if "password" in data.get("error", "").lower():
                print_test_result("Login with missing password", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("Login with missing password", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("Login with missing password", False, 
                f"Expected 400, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("Login with missing password", False, f"Exception: {str(e)}")
        return False

def test_me_valid_token(token):
    """Test GET /api/me with valid Bearer token"""
    print("🧪 Testing GET /api/me with valid Bearer token...")
    
    try:
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        response = requests.get(f"{API_BASE}/me", headers=headers, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if (data.get("success") and 
                data.get("user") and
                data["user"].get("id") and
                data["user"].get("email") and
                "password" not in data["user"]):
                print_test_result("GET /api/me with valid token", True, 
                    f"User data retrieved: {data['user']['email']}")
                return True
            else:
                print_test_result("GET /api/me with valid token", False, 
                    f"Invalid response structure: {data}")
                return False
        else:
            print_test_result("GET /api/me with valid token", False, 
                f"Status: {response.status_code}, Response: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("GET /api/me with valid token", False, f"Exception: {str(e)}")
        return False

def test_me_no_token():
    """Test GET /api/me without token"""
    print("🧪 Testing GET /api/me without token...")
    
    try:
        response = requests.get(f"{API_BASE}/me", timeout=30)
        
        if response.status_code == 401:
            data = response.json()
            if "not authenticated" in data.get("error", "").lower():
                print_test_result("GET /api/me without token", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("GET /api/me without token", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("GET /api/me without token", False, 
                f"Expected 401, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("GET /api/me without token", False, f"Exception: {str(e)}")
        return False

def test_me_invalid_token():
    """Test GET /api/me with invalid token"""
    print("🧪 Testing GET /api/me with invalid token...")
    
    try:
        headers = {
            "Authorization": "Bearer invalid-token-12345"
        }
        
        response = requests.get(f"{API_BASE}/me", headers=headers, timeout=30)
        
        if response.status_code == 401:
            data = response.json()
            if "not authenticated" in data.get("error", "").lower():
                print_test_result("GET /api/me with invalid token", True, 
                    f"Correctly rejected: {data['error']}")
                return True
            else:
                print_test_result("GET /api/me with invalid token", False, 
                    f"Wrong error message: {data}")
                return False
        else:
            print_test_result("GET /api/me with invalid token", False, 
                f"Expected 401, got {response.status_code}: {response.text}")
            return False
            
    except Exception as e:
        print_test_result("GET /api/me with invalid token", False, f"Exception: {str(e)}")
        return False

def main():
    """Run all auth endpoint tests"""
    print("=" * 60)
    print("🚀 DeepCrop Auth Backend API Testing")
    print(f"📍 Testing against: {API_BASE}")
    print(f"🕐 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print()
    
    # Track test results
    results = {
        "passed": 0,
        "failed": 0,
        "total": 0
    }
    
    # Test registration endpoints
    print("📝 REGISTRATION TESTS")
    print("-" * 30)
    
    # Test valid registration first
    token, user = test_register_valid()
    results["total"] += 1
    if token:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Test registration validation
    test_cases = [
        test_register_duplicate_email,
        test_register_password_mismatch,
        test_register_invalid_email,
        test_register_short_password,
        test_register_missing_fullname
    ]
    
    for test_case in test_cases:
        results["total"] += 1
        if test_case():
            results["passed"] += 1
        else:
            results["failed"] += 1
    
    print("\n" + "=" * 60)
    print("🔐 LOGIN TESTS")
    print("-" * 30)
    
    # Test valid login
    login_token, login_user = test_login_valid()
    results["total"] += 1
    if login_token:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Test login validation
    login_test_cases = [
        test_login_wrong_password,
        test_login_nonexistent_email,
        test_login_missing_password
    ]
    
    for test_case in login_test_cases:
        results["total"] += 1
        if test_case():
            results["passed"] += 1
        else:
            results["failed"] += 1
    
    print("\n" + "=" * 60)
    print("👤 USER PROFILE TESTS")
    print("-" * 30)
    
    # Use token from login or registration
    test_token = login_token or token
    
    if test_token:
        results["total"] += 1
        if test_me_valid_token(test_token):
            results["passed"] += 1
        else:
            results["failed"] += 1
    else:
        print("❌ No valid token available for /api/me testing")
        results["total"] += 1
        results["failed"] += 1
    
    # Test /api/me validation
    me_test_cases = [
        test_me_no_token,
        test_me_invalid_token
    ]
    
    for test_case in me_test_cases:
        results["total"] += 1
        if test_case():
            results["passed"] += 1
        else:
            results["failed"] += 1
    
    # Final summary
    print("\n" + "=" * 60)
    print("📊 FINAL TEST SUMMARY")
    print("=" * 60)
    print(f"✅ Passed: {results['passed']}")
    print(f"❌ Failed: {results['failed']}")
    print(f"📈 Total:  {results['total']}")
    print(f"📊 Success Rate: {(results['passed']/results['total']*100):.1f}%")
    print(f"🕐 Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Return exit code based on results
    if results["failed"] == 0:
        print("🎉 ALL TESTS PASSED!")
        return 0
    else:
        print(f"⚠️  {results['failed']} TEST(S) FAILED")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)