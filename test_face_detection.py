#!/usr/bin/env python3
"""
Test script to debug face detection issues
"""
import cv2
import face_recognition
import numpy as np
from PIL import Image
import base64
import io

def test_camera_face_detection():
    """Test face detection using webcam"""
    print("Testing face detection with webcam...")
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return False
    
    print("Press 'q' to quit, 's' to test face detection on current frame")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Find faces
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
        
        # Draw rectangles around faces
        for (top, right, bottom, left) in face_locations:
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        
        # Display info
        cv2.putText(frame, f"Faces detected: {len(face_locations)}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        cv2.imshow('Face Detection Test', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            print(f"Current frame: {len(face_locations)} faces detected")
            if len(face_encodings) > 0:
                print("✓ Face encoding successful")
            else:
                print("✗ No face encodings generated")
    
    cap.release()
    cv2.destroyAllWindows()
    return True

def test_image_face_detection(image_path=None):
    """Test face detection on a static image"""
    if image_path:
        try:
            image = face_recognition.load_image_file(image_path)
            face_locations = face_recognition.face_locations(image)
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            print(f"Image: {image_path}")
            print(f"Faces detected: {len(face_locations)}")
            print(f"Face encodings: {len(face_encodings)}")
            
            return len(face_encodings) > 0
        except Exception as e:
            print(f"Error processing image: {e}")
            return False
    else:
        print("No image path provided")
        return False

def test_base64_face_detection():
    """Test the base64 face detection function"""
    print("Testing base64 face detection...")
    
    # Capture a frame from webcam
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()
    
    if not ret:
        print("Could not capture frame from webcam")
        return False
    
    # Convert to base64
    _, buffer = cv2.imencode('.jpg', frame)
    img_base64 = base64.b64encode(buffer).decode()
    img_data_url = f"data:image/jpeg;base64,{img_base64}"
    
    try:
        from face_utils import get_face_encoding_from_base64
        encoding = get_face_encoding_from_base64(img_data_url)
        print("✓ Base64 face detection successful")
        print(f"Encoding length: {len(encoding)}")
        return True
    except Exception as e:
        print(f"✗ Base64 face detection failed: {e}")
        return False

def check_dependencies():
    """Check if all required libraries are installed"""
    print("Checking dependencies...")
    
    try:
        import face_recognition
        print(f"✓ face_recognition: {face_recognition.__version__}")
    except ImportError as e:
        print(f"✗ face_recognition: {e}")
        return False
    
    try:
        import cv2
        print(f"✓ opencv-python: {cv2.__version__}")
    except ImportError as e:
        print(f"✗ opencv-python: {e}")
        return False
    
    try:
        import PIL
        print(f"✓ Pillow: {PIL.__version__}")
    except ImportError as e:
        print(f"✗ Pillow: {e}")
        return False
    
    try:
        import dlib
        print(f"✓ dlib available")
    except ImportError as e:
        print(f"⚠ dlib: {e} (face_recognition may not work properly)")
    
    return True

if __name__ == "__main__":
    print("=== Face Detection Debug Tool ===\n")
    
    # Check dependencies first
    if not check_dependencies():
        print("\nPlease install missing dependencies:")
        print("pip install face-recognition opencv-python Pillow")
        exit(1)
    
    print("\nSelect test option:")
    print("1. Test webcam face detection")
    print("2. Test base64 face detection")
    print("3. Test image file (provide path)")
    print("4. Run all tests")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        test_camera_face_detection()
    elif choice == "2":
        test_base64_face_detection()
    elif choice == "3":
        path = input("Enter image path: ").strip()
        test_image_face_detection(path)
    elif choice == "4":
        print("\n--- Running all tests ---")
        check_dependencies()
        print("\n1. Testing base64 detection:")
        test_base64_face_detection()
        print("\n2. Testing webcam detection:")
        test_camera_face_detection()
    else:
        print("Invalid choice")