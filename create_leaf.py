#!/usr/bin/env python3
"""
Create a simple test leaf image
"""

from PIL import Image, ImageDraw
import numpy as np

def create_leaf_image():
    # Create a simple leaf-like shape
    width, height = 400, 300
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple leaf shape
    # Main leaf body (ellipse)
    draw.ellipse([50, 50, 350, 250], fill='green', outline='darkgreen', width=3)
    
    # Leaf vein (line down the middle)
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
    print("Created synthetic leaf image: synthetic_leaf.jpg")

if __name__ == "__main__":
    create_leaf_image()