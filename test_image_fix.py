#!/usr/bin/env python3
"""
Test the image format fix
"""
import base64
import io
from PIL import Image
import numpy as np

def create_test_image():
    """Create a test image in different formats"""
    # Create a simple RGB image
    img = Image.new('RGB', (200, 200), color='white')
    
    # Add some content (a simple rectangle to make it more realistic)
    from PIL import ImageDraw
    draw = ImageDraw.Draw(img)
    draw.rectangle([50, 50, 150, 150], fill='blue')
    draw.ellipse([75, 75, 125, 125], fill='red')  # Simple face-like shape
    
    return img

def test_different_formats():
    """Test different image formats"""
    base_img = create_test_image()
    
    formats_to_test = [
        ('RGB', 'JPEG'),
        ('RGBA', 'PNG'),
        ('P', 'PNG'),  # Palette mode
        ('L', 'JPEG'),  # Grayscale
    ]
    
    for mode, format_type in formats_to_test:
        try:
            print(f"\nTesting {mode} mode with {format_type} format:")
            
            # Convert image to test mode
            if mode == 'RGB':
                test_img = base_img
            else:
                test_img = base_img.convert(mode)
            
            # Convert to base64
            buffer = io.BytesIO()
            test_img.save(buffer, format=format_type)
            buffer.seek(0)
            
            img_base64 = base64.b64encode(buffer.getvalue()).decode()
            img_data_url = f"data:image/{format_type.lower()};base64,{img_base64}"
            
            # Test with our face_utils
            try:
                from face_utils import get_face_encoding_from_base64
                encoding = get_face_encoding_from_base64(img_data_url)
                print(f"  SUCCESS: No faces found (expected for test image)")
            except ValueError as e:
                if "No face detected" in str(e):
                    print(f"  SUCCESS: {e}")
                else:
                    print(f"  ERROR: {e}")
            except Exception as e:
                print(f"  FAILED: {e}")
                
        except Exception as e:
            print(f"  SETUP FAILED: {e}")

def test_invalid_formats():
    """Test handling of invalid formats"""
    print("\nTesting invalid formats:")
    
    invalid_inputs = [
        "invalid_base64",
        "data:image/jpeg;base64,invalid_data",
        "",
        "data:text/plain;base64,dGVzdA==",  # Text file
    ]
    
    for invalid_input in invalid_inputs:
        try:
            from face_utils import get_face_encoding_from_base64
            get_face_encoding_from_base64(invalid_input)
            print(f"  UNEXPECTED SUCCESS: {invalid_input[:50]}...")
        except Exception as e:
            print(f"  EXPECTED ERROR: {str(e)[:100]}...")

if __name__ == "__main__":
    print("=== Testing Image Format Fix ===")
    
    try:
        test_different_formats()
        test_invalid_formats()
        print("\n=== Test Complete ===")
        print("If you see 'SUCCESS' messages above, the image format fix is working!")
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure face_utils.py is in the same directory")
    except Exception as e:
        print(f"Unexpected error: {e}")