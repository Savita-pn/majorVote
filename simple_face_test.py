#!/usr/bin/env python3
"""
Simple face detection test
"""
import sys

def check_face_recognition():
    try:
        import face_recognition
        print("face_recognition imported successfully")
        
        # Test with a simple image creation
        import numpy as np
        from PIL import Image
        import io
        
        # Create a simple test image (black square)
        test_img = np.zeros((100, 100, 3), dtype=np.uint8)
        pil_img = Image.fromarray(test_img)
        
        # Convert to bytes
        img_buffer = io.BytesIO()
        pil_img.save(img_buffer, format='JPEG')
        img_buffer.seek(0)
        
        # Try to load with face_recognition
        img = face_recognition.load_image_file(img_buffer)
        print("Image loading works")
        
        # Try face detection (should find 0 faces in black image)
        encodings = face_recognition.face_encodings(img)
        print(f"Face detection works - found {len(encodings)} faces (expected 0)")
        
        return True
        
    except ImportError as e:
        print(f"Import error: {e}")
        return False
    except Exception as e:
        print(f"Face recognition error: {e}")
        return False

def test_your_face_utils():
    try:
        from face_utils import get_face_encoding_from_base64
        print("face_utils imported successfully")
        
        # Test with invalid base64 (should fail gracefully)
        try:
            get_face_encoding_from_base64("invalid_base64")
        except Exception as e:
            print(f"Expected error for invalid input: {e}")
        
        return True
    except ImportError as e:
        print(f"face_utils import error: {e}")
        return False

if __name__ == "__main__":
    print("=== Simple Face Detection Test ===")
    
    print("\n1. Testing face_recognition library:")
    if check_face_recognition():
        print("SUCCESS: face_recognition library works")
    else:
        print("FAILED: face_recognition library has issues")
    
    print("\n2. Testing your face_utils:")
    if test_your_face_utils():
        print("SUCCESS: face_utils can be imported")
    else:
        print("FAILED: face_utils has issues")
    
    print("\n=== Test Complete ===")