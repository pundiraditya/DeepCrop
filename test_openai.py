#!/usr/bin/env python3
"""
Test OpenAI API key directly
"""

import openai
import os

# Load environment variables
with open('/app/.env', 'r') as f:
    for line in f:
        if line.strip() and not line.startswith('#'):
            key, value = line.strip().split('=', 1)
            os.environ[key] = value

api_key = os.environ.get('OPENAI_API_KEY')
print(f"API Key (first 20 chars): {api_key[:20]}...")

client = openai.OpenAI(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Hello, just testing the API"}],
        max_tokens=10
    )
    print("✅ OpenAI API is working")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ OpenAI API error: {e}")