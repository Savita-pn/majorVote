# face_utils.py
import io
import base64
from PIL import Image
import face_recognition
import numpy as np

# Check if dlib is properly installed
DLIB_AVAILABLE = False
try:
    import dlib
    # Test if dlib is working
    test_detector = dlib.get_frontal_face_detector()
    DLIB_AVAILABLE = True
    print("dlib is available and working")
except Exception as e:
    print(f"dlib not available: {e}")
    DLIB_AVAILABLE = False

# Import OpenCV fallback
try:
    from face_utils_opencv import opencv_face_encoding_from_base64, opencv_compare_encodings
    OPENCV_AVAILABLE = True
    print("OpenCV fallback available")
except ImportError:
    OPENCV_AVAILABLE = False
    print("OpenCV fallback not available")

try:
    from fer import FER
    emotion_detector = FER(mtcnn=True)
except ImportError:
    emotion_detector = None
    print("FER not installed. Emotion detection disabled.")




def _b64_to_image_array(b64_string):
    try:
        # Accepts either 'data:image/png;base64,...' or raw base64
        if ',' in b64_string:
            _, b64data = b64_string.split(',', 1)
        else:
            b64data = b64_string
        
        # Decode base64
        img_bytes = base64.b64decode(b64data)
        
        # Use face_recognition's built-in image loading with preprocessing
        try:
            # Method 1: Direct face_recognition loading
            img_array = face_recognition.load_image_file(io.BytesIO(img_bytes))
            
            # Ensure it's in the right format
            if len(img_array.shape) == 3 and img_array.shape[2] == 3:
                # Already RGB, ensure uint8
                if img_array.dtype != np.uint8:
                    if img_array.max() <= 1.0:
                        img_array = (img_array * 255).astype(np.uint8)
                    else:
                        img_array = img_array.astype(np.uint8)
                return img_array
        except:
            pass  # Fall back to PIL method
        
        # Method 2: PIL preprocessing then convert
        pil_img = Image.open(io.BytesIO(img_bytes))
        
        # Convert to RGB format
        if pil_img.mode in ('RGBA', 'LA', 'P'):
            # Handle transparency by adding white background
            background = Image.new('RGB', pil_img.size, (255, 255, 255))
            if pil_img.mode == 'P':
                pil_img = pil_img.convert('RGBA')
            if pil_img.mode in ('RGBA', 'LA'):
                background.paste(pil_img, mask=pil_img.split()[-1])
            else:
                background.paste(pil_img)
            pil_img = background
        elif pil_img.mode != 'RGB':
            pil_img = pil_img.convert('RGB')
        
        # Save as JPEG and reload with face_recognition
        img_buffer = io.BytesIO()
        pil_img.save(img_buffer, format='JPEG', quality=95)
        img_buffer.seek(0)
        
        # Load with face_recognition
        img_array = face_recognition.load_image_file(img_buffer)
        
        # Final validation
        if img_array.dtype != np.uint8:
            if img_array.max() <= 1.0:
                img_array = (img_array * 255).astype(np.uint8)
            else:
                img_array = img_array.astype(np.uint8)
        
        return img_array
        
    except Exception as e:
        print(f"Image processing error: {e}")
        raise ValueError(f'Failed to process image: {str(e)}. Ensure image is a valid JPEG/PNG format.')


def get_face_encoding_from_base64(b64_string):
    # Try dlib-based face_recognition first if available
    if DLIB_AVAILABLE:
        try:
            return _get_dlib_face_encoding(b64_string)
        except Exception as e:
            print(f"dlib face detection failed: {e}")
            if OPENCV_AVAILABLE:
                print("Falling back to OpenCV face detection...")
            else:
                raise ValueError(f'Face detection failed: {str(e)}')
    
    # Fallback to OpenCV if dlib is not available or failed
    if OPENCV_AVAILABLE:
        try:
            return opencv_face_encoding_from_base64(b64_string)
        except Exception as e:
            print(f"OpenCV face detection failed: {e}")
            raise ValueError(f'All face detection methods failed: {str(e)}')
    
    # No face detection available
    raise ValueError('No face detection libraries available. Please install dlib or ensure OpenCV is working.')

def _get_dlib_face_encoding(b64_string):
    """Original dlib-based face encoding"""
    try:
        img = _b64_to_image_array(b64_string)
        
        # Validate image array
        if img is None or img.size == 0:
            raise ValueError('Invalid image data received')
        
        print(f"Image shape: {img.shape}, dtype: {img.dtype}, min: {img.min()}, max: {img.max()}")
        
        # Ensure image is contiguous in memory (sometimes fixes the error)
        if not img.flags['C_CONTIGUOUS']:
            img = np.ascontiguousarray(img)
            print("Made image contiguous in memory")
        
        # Try face detection with different models
        try:
            # First try with HOG model (more reliable)
            face_locations = face_recognition.face_locations(img, model='hog')
            encodings = face_recognition.face_encodings(img, face_locations)
            
            if len(encodings) == 0:
                # Try with default model
                face_locations = face_recognition.face_locations(img)
                encodings = face_recognition.face_encodings(img, face_locations)
            
            if len(encodings) == 0:
                # Try with CNN model if available
                try:
                    face_locations = face_recognition.face_locations(img, model='cnn')
                    encodings = face_recognition.face_encodings(img, face_locations)
                except:
                    pass  # CNN model might not be available
            
        except Exception as detection_error:
            print(f"Face detection error: {detection_error}")
            # Try one more time with a copy of the array
            try:
                img_copy = img.copy()
                face_locations = face_recognition.face_locations(img_copy, model='hog')
                encodings = face_recognition.face_encodings(img_copy, face_locations)
            except Exception as final_error:
                print(f"Final attempt failed: {final_error}")
                raise ValueError(f'dlib face detection failed: {str(detection_error)}')
        
        if len(encodings) == 0:
            raise ValueError('No face detected with dlib. Please ensure: 1) Face is clearly visible 2) Good lighting 3) Look directly at camera 4) Remove glasses/mask if needed')
        
        if len(encodings) > 1:
            raise ValueError('Multiple faces detected. Please ensure only one person is in the photo.')
        
        return encodings[0].tolist()
        
    except ValueError:
        raise  # Re-raise ValueError as-is
    except Exception as e:
        print(f"Unexpected error in dlib face encoding: {e}")
        raise ValueError(f'dlib face processing failed: {str(e)}')


def compare_encodings(known_encoding, candidate_encoding, tolerance=0.9):
    try:
        # Check if encodings are from the same system (dlib vs OpenCV)
        if len(known_encoding) == len(candidate_encoding):
            # Same length, likely same system
            if len(known_encoding) == 128:  # dlib encoding
                if DLIB_AVAILABLE:
                    ke = np.array(known_encoding)
                    ce = np.array(candidate_encoding)
                    result = face_recognition.compare_faces([ke], ce, tolerance=tolerance)
                    distance = face_recognition.face_distance([ke], ce)[0]
                    print(f"dlib face comparison - Distance: {distance:.3f}, Match: {result[0]}, Tolerance: {tolerance}")
                    return result[0], float(distance)
            else:  # OpenCV encoding
                if OPENCV_AVAILABLE:
                    return opencv_compare_encodings(known_encoding, candidate_encoding, tolerance)
        
        # Fallback: try both methods
        if DLIB_AVAILABLE and len(known_encoding) == 128 and len(candidate_encoding) == 128:
            ke = np.array(known_encoding)
            ce = np.array(candidate_encoding)
            result = face_recognition.compare_faces([ke], ce, tolerance=tolerance)
            distance = face_recognition.face_distance([ke], ce)[0]
            print(f"dlib face comparison - Distance: {distance:.3f}, Match: {result[0]}, Tolerance: {tolerance}")
            return result[0], float(distance)
        elif OPENCV_AVAILABLE:
            return opencv_compare_encodings(known_encoding, candidate_encoding, tolerance)
        else:
            print("No face comparison method available")
            return False, 1.0
            
    except Exception as e:
        print(f"Face comparison error: {e}")
        # Try OpenCV fallback
        if OPENCV_AVAILABLE:
            try:
                return opencv_compare_encodings(known_encoding, candidate_encoding, tolerance)
            except:
                pass
        return False, 1.0

def detect_emotion_security(b64_string):
    """Detect emotions to identify potential coercion or duress"""
    if not emotion_detector:
        return True, "Emotion detection not available"
    
    try:
        img = _b64_to_image_array(b64_string)
        emotions = emotion_detector.detect_emotions(img)
        
        if not emotions:
            return True, "No face detected for emotion analysis"
        
        # Get dominant emotion
        emotion_scores = emotions[0]['emotions']
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        confidence = emotion_scores[dominant_emotion]
        
        # Security flags for concerning emotions
        concerning_emotions = ['fear', 'sad', 'angry']
        stress_threshold = 0.6
        
        if dominant_emotion in concerning_emotions and confidence > stress_threshold:
            return False, f"Security alert: {dominant_emotion} detected ({confidence:.1%}). Please ensure you are voting freely."
        
        # Check for very low happiness/neutral (potential duress)
        if emotion_scores.get('happy', 0) < 0.1 and emotion_scores.get('neutral', 0) < 0.3:
            return False, "Security alert: Emotional distress detected. Please ensure you are voting without pressure."
        
        return True, f"Emotion check passed: {dominant_emotion} ({confidence:.1%})"
        
    except Exception as e:
        print(f"Emotion detection error: {e}")
        return True, "Emotion detection failed, proceeding with vote"

def detect_multiple_faces(image_data_url):
    """Detect number of faces in image for security verification"""
    try:
        import cv2
        import numpy as np
        
        # Convert base64 to image array
        img = _b64_to_image_array(image_data_url)
        
        # Try dlib first if available
        if DLIB_AVAILABLE:
            try:
                import dlib
                detector = dlib.get_frontal_face_detector()
                gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
                faces = detector(gray)
                return len(faces)
            except Exception as e:
                print(f"dlib multiple face detection failed: {e}")
        
        # Fallback to OpenCV Haar cascades
        try:
            import cv2
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            return len(faces)
        except Exception as e:
            print(f"OpenCV multiple face detection failed: {e}")
            
        # Final fallback using face_recognition
        try:
            face_locations = face_recognition.face_locations(img)
            return len(face_locations)
        except Exception as e:
            print(f"face_recognition multiple face detection failed: {e}")
            return 1  # Assume single face if all detection methods fail
            
    except Exception as e:
        print(f"Error detecting multiple faces: {e}")
        return 1  # Assume single face if detection fails
