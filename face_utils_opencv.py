#!/usr/bin/env python3
"""
Alternative face detection using OpenCV (fallback when dlib fails)
"""
import cv2
import numpy as np
import base64
import io
from PIL import Image
import os

# Try to load OpenCV face detection models
def load_opencv_models():
    """Load OpenCV face detection models"""
    models = {}
    
    # Try to find OpenCV data directory
    opencv_data_dir = cv2.data.haarcascades if hasattr(cv2.data, 'haarcascades') else None
    
    if opencv_data_dir:
        face_cascade_path = os.path.join(opencv_data_dir, 'haarcascade_frontalface_default.xml')
        if os.path.exists(face_cascade_path):
            models['face_cascade'] = cv2.CascadeClassifier(face_cascade_path)
        
        eye_cascade_path = os.path.join(opencv_data_dir, 'haarcascade_eye.xml')
        if os.path.exists(eye_cascade_path):
            models['eye_cascade'] = cv2.CascadeClassifier(eye_cascade_path)
    
    return models

# Load models once
OPENCV_MODELS = load_opencv_models()

def opencv_detect_faces(img_array):
    """Detect faces using OpenCV Haar cascades"""
    try:
        if 'face_cascade' not in OPENCV_MODELS:
            raise ValueError("OpenCV face detection models not available")
        
        face_cascade = OPENCV_MODELS['face_cascade']
        
        # Convert to grayscale for detection
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        return faces
    except Exception as e:
        print(f"OpenCV face detection error: {e}")
        return []

def create_simple_face_encoding(img_array, face_rect):
    """Create a simple face 'encoding' using image features"""
    try:
        x, y, w, h = face_rect
        
        # Extract face region
        face_region = img_array[y:y+h, x:x+w]
        
        # Resize to standard size
        face_resized = cv2.resize(face_region, (64, 64))
        
        # Convert to grayscale
        if len(face_resized.shape) == 3:
            face_gray = cv2.cvtColor(face_resized, cv2.COLOR_RGB2GRAY)
        else:
            face_gray = face_resized
        
        # Create simple feature vector (histogram + basic stats)
        hist = cv2.calcHist([face_gray], [0], None, [256], [0, 256])
        hist = hist.flatten()
        
        # Add some basic statistics
        mean_val = np.mean(face_gray)
        std_val = np.std(face_gray)
        
        # Combine features
        encoding = np.concatenate([hist, [mean_val, std_val]])
        
        # Normalize
        encoding = encoding / (np.linalg.norm(encoding) + 1e-7)
        
        return encoding.tolist()
        
    except Exception as e:
        print(f"Simple encoding error: {e}")
        return None

def opencv_face_encoding_from_base64(b64_string):
    """OpenCV-based face encoding (fallback method)"""
    try:
        # Decode base64 image
        if ',' in b64_string:
            _, b64data = b64_string.split(',', 1)
        else:
            b64data = b64_string
        
        img_bytes = base64.b64decode(b64data)
        
        # Load image with PIL then convert to OpenCV format
        pil_img = Image.open(io.BytesIO(img_bytes))
        
        # Convert to RGB
        if pil_img.mode != 'RGB':
            pil_img = pil_img.convert('RGB')
        
        # Convert to numpy array
        img_array = np.array(pil_img)
        
        # Detect faces
        faces = opencv_detect_faces(img_array)
        
        if len(faces) == 0:
            raise ValueError('No face detected using OpenCV. Ensure face is clearly visible and well-lit.')
        
        if len(faces) > 1:
            raise ValueError('Multiple faces detected. Please ensure only one person is in the photo.')
        
        # Create encoding for the detected face
        encoding = create_simple_face_encoding(img_array, faces[0])
        
        if encoding is None:
            raise ValueError('Failed to create face encoding')
        
        return encoding
        
    except Exception as e:
        print(f"OpenCV face encoding error: {e}")
        raise ValueError(f'OpenCV face detection failed: {str(e)}')

def opencv_compare_encodings(known_encoding, candidate_encoding, tolerance=0.6):
    """Compare face encodings using cosine similarity"""
    try:
        ke = np.array(known_encoding)
        ce = np.array(candidate_encoding)
        
        # Calculate cosine similarity
        dot_product = np.dot(ke, ce)
        norm_product = np.linalg.norm(ke) * np.linalg.norm(ce)
        
        if norm_product == 0:
            return False, 1.0
        
        similarity = dot_product / norm_product
        distance = 1 - similarity
        
        # Match if distance is below tolerance
        match = distance < tolerance
        
        print(f"OpenCV face comparison - Distance: {distance:.3f}, Match: {match}, Tolerance: {tolerance}")
        
        return match, float(distance)
        
    except Exception as e:
        print(f"OpenCV face comparison error: {e}")
        return False, 1.0

def test_opencv_face_detection():
    """Test OpenCV face detection"""
    print("Testing OpenCV face detection...")
    
    if not OPENCV_MODELS:
        print("No OpenCV models available")
        return False
    
    # Create a test image
    test_img = np.zeros((200, 200, 3), dtype=np.uint8)
    test_img[50:150, 50:150] = [255, 255, 255]  # White square
    
    faces = opencv_detect_faces(test_img)
    print(f"Detected {len(faces)} faces in test image")
    
    return True

if __name__ == "__main__":
    test_opencv_face_detection()