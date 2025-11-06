#!/usr/bin/env python3
"""
Check face_recognition library compatibility
"""
import numpy as np
import face_recognition
from PIL import Image
import io

def check_face_recognition_version():
    """Check face_recognition version and dependencies"""
    print("=== Face Recognition Library Check ===")
    
    try:
        print(f"face_recognition version: {face_recognition.__version__}")
    except:
        print("face_recognition version: unknown")
    
    try:
        import dlib
        print(f"dlib version: {dlib.version}")
    except ImportError:
        print("dlib: NOT INSTALLED (this might be the issue)")
        return False
    except Exception as e:
        print(f"dlib error: {e}")
        return False
    
    try:
        import cv2
        print(f"opencv version: {cv2.__version__}")
    except ImportError:
        print("opencv: NOT INSTALLED")
    
    return True

def test_simple_array():
    """Test with a simple numpy array"""
    print("\n=== Testing Simple Array ===")
    
    # Create a simple RGB image array
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    img[30:70, 30:70] = [255, 255, 255]  # White square
    
    print(f"Array shape: {img.shape}")
    print(f"Array dtype: {img.dtype}")
    print(f"Array min/max: {img.min()}/{img.max()}")
    print(f"Array contiguous: {img.flags['C_CONTIGUOUS']}")
    
    try:
        locations = face_recognition.face_locations(img)
        print(f"SUCCESS: Found {len(locations)} faces (expected 0)")
        return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False

def test_real_image():
    """Test with a real image file if available"""
    print("\n=== Testing Real Image Loading ===")
    
    # Create a simple test image
    pil_img = Image.new('RGB', (200, 200), 'white')
    
    # Save to bytes
    img_buffer = io.BytesIO()
    pil_img.save(img_buffer, format='JPEG')
    img_buffer.seek(0)
    
    try:
        # Test face_recognition.load_image_file
        img = face_recognition.load_image_file(img_buffer)
        print(f"Image loaded: shape={img.shape}, dtype={img.dtype}")
        
        locations = face_recognition.face_locations(img)
        print(f"SUCCESS: Found {len(locations)} faces")
        return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False

def suggest_fix():
    """Suggest potential fixes"""
    print("\n=== Suggested Fixes ===")
    print("1. Reinstall face_recognition and dlib:")
    print("   pip uninstall face_recognition dlib")
    print("   pip install dlib")
    print("   pip install face_recognition")
    print()
    print("2. Try alternative installation:")
    print("   conda install -c conda-forge dlib")
    print("   pip install face_recognition")
    print()
    print("3. Use pre-compiled wheels:")
    print("   pip install --upgrade cmake")
    print("   pip install dlib --no-cache-dir")
    print()
    print("4. Check system requirements:")
    print("   - Visual Studio Build Tools (Windows)")
    print("   - CMake")
    print("   - Python development headers")

if __name__ == "__main__":
    has_dlib = check_face_recognition_version()
    
    if not has_dlib:
        print("\nERROR: dlib is not properly installed!")
        suggest_fix()
    else:
        array_works = test_simple_array()
        image_works = test_real_image()
        
        if not array_works or not image_works:
            print("\nface_recognition library has issues!")
            suggest_fix()
        else:
            print("\nface_recognition library appears to be working correctly.")
            print("The issue might be in your specific image processing pipeline.")