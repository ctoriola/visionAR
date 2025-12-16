"""
VisionAR - Flask Backend Application
Provides real-time object detection with AR overlay for accessibility
"""

from flask import Flask, render_template, Response, jsonify, request
from flask_cors import CORS
import cv2
import numpy as np
from ultralytics import YOLO
from ultralytics.nn.tasks import DetectionModel
import ultralytics.nn.modules as yolo_modules
import torch
import torch.nn as nn
import inspect
import pyttsx3
import threading
import time
from datetime import datetime
import os

# Patch torch.load to ensure YOLO checkpoints can be loaded under PyTorch 2.6+
try:
    _original_torch_load = torch.load
    _torch_load_sig = inspect.signature(torch.load)

    def _patched_torch_load(*args, **kwargs):
        """Wrapper around torch.load that forces weights_only=False when supported.

        PyTorch 2.6 changed the default of weights_only to True, which breaks
        loading of Ultralytics YOLO checkpoints that rely on pickled classes.
        For this trusted checkpoint source, we explicitly set weights_only=False.
        """
        if 'weights_only' in _torch_load_sig.parameters and 'weights_only' not in kwargs:
            kwargs['weights_only'] = False
        return _original_torch_load(*args, **kwargs)

    torch.load = _patched_torch_load
except Exception as e:
    # If patching fails (older PyTorch without weights_only or signature issues),
    # continue with the original torch.load implementation.
    print(f"Warning patching torch.load: {e}")

# Initialize Flask application
app = Flask(__name__)
CORS(app)  # Enable CORS for cross-origin requests

# Global variables for video capture and model
camera = None
model = None
detection_active = False
last_detections = []
tts_engine = None
tts_lock = threading.Lock()

# Configuration
CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence for detection
MODEL_PATH = "yolov8n.pt"  # YOLOv8 Nano model (lightweight)
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Configure PyTorch safe globals for YOLO weights loading on PyTorch 2.6+
try:
    # Newer versions of PyTorch (2.6+) require explicitly allowing certain
    # classes when loading pickled checkpoints with weights_only=True.
    # We trust the official Ultralytics YOLO weights, so we allowlist:
    #   - DetectionModel
    #   - nn.Sequential
    #   - All classes defined in ultralytics.nn.modules (Conv, C2f, etc.)
    if hasattr(torch.serialization, "add_safe_globals"):
        safe_classes = [DetectionModel, nn.Sequential]
        for name, obj in vars(yolo_modules).items():
            if inspect.isclass(obj):
                safe_classes.append(obj)
        torch.serialization.add_safe_globals(safe_classes)
except Exception as e:
    # If this configuration fails (older PyTorch, API differences, etc.),
    # we continue without crashing; YOLO may still load normally.
    print(f"Warning configuring torch safe globals: {e}")

def initialize_model():
    """
    Initialize the YOLO object detection model
    Downloads the model automatically if not present
    """
    global model
    try:
        print("Loading YOLO model...")
        model = YOLO(MODEL_PATH)  # YOLOv8 Nano - lightweight and fast
        print("Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

def initialize_tts():
    """
    Initialize text-to-speech engine for audio feedback
    Uses pyttsx3 for offline TTS capability
    """
    global tts_engine
    try:
        tts_engine = pyttsx3.init()
        tts_engine.setProperty('rate', 150)  # Speed of speech
        tts_engine.setProperty('volume', 0.9)  # Volume level
        print("TTS engine initialized successfully!")
        return True
    except Exception as e:
        print(f"Error initializing TTS: {e}")
        return False

def speak_text(text):
    """
    Speak text using TTS engine in a separate thread
    Prevents blocking the main detection loop
    """
    def _speak():
        with tts_lock:
            try:
                tts_engine.say(text)
                tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
    
    # Run TTS in separate thread to avoid blocking
    threading.Thread(target=_speak, daemon=True).start()

def get_camera():
    """
    Initialize and return camera object
    Attempts multiple camera indices if default fails
    """
    global camera
    if camera is None or not camera.isOpened():
        # Try different camera indices (0, 1, 2)
        for i in range(3):
            camera = cv2.VideoCapture(i)
            if camera.isOpened():
                camera.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
                camera.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
                print(f"Camera {i} opened successfully!")
                return camera
        print("Failed to open any camera")
        return None
    return camera

def detect_objects(frame):
    """
    Perform object detection on a frame using YOLO
    Returns annotated frame and list of detected objects
    
    Args:
        frame: Input image frame from camera
        
    Returns:
        tuple: (annotated_frame, detections_list)
    """
    global last_detections
    
    if model is None:
        return frame, []
    
    try:
        # Run YOLO inference
        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        
        # Extract detection information
        detections = []
        annotated_frame = frame.copy()
        
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Get bounding box coordinates
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                confidence = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = model.names[class_id]
                
                # Store detection info
                detections.append({
                    'class': class_name,
                    'confidence': confidence,
                    'bbox': [int(x1), int(y1), int(x2), int(y2)]
                })
                
                # Draw bounding box with AR-style overlay
                color = (0, 255, 0)  # Green for detected objects
                thickness = 2
                
                # Draw rectangle
                cv2.rectangle(annotated_frame, 
                            (int(x1), int(y1)), 
                            (int(x2), int(y2)), 
                            color, thickness)
                
                # Create label with class name and confidence
                label = f"{class_name}: {confidence:.2f}"
                
                # Draw label background for better visibility
                (label_width, label_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                cv2.rectangle(annotated_frame,
                            (int(x1), int(y1) - label_height - 10),
                            (int(x1) + label_width, int(y1)),
                            color, -1)
                
                # Draw label text
                cv2.putText(annotated_frame, label,
                          (int(x1), int(y1) - 5),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                          (0, 0, 0), 2)
        
        last_detections = detections
        return annotated_frame, detections
        
    except Exception as e:
        print(f"Detection error: {e}")
        return frame, []

def generate_frames():
    """
    Generator function for video streaming
    Yields frames as MJPEG stream for browser display
    """
    global detection_active
    
    camera = get_camera()
    if camera is None:
        return
    
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Perform object detection if active
        if detection_active:
            frame, detections = detect_objects(frame)
        
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
            
        frame_bytes = buffer.tobytes()
        
        # Yield frame in multipart format for streaming
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    """
    Render main application page
    """
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """
    Video streaming route
    Returns MJPEG stream of camera feed with detections
    """
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/start_detection', methods=['POST'])
def start_detection():
    """
    API endpoint to start object detection
    """
    global detection_active
    detection_active = True
    return jsonify({'status': 'success', 'message': 'Detection started'})

@app.route('/stop_detection', methods=['POST'])
def stop_detection():
    """
    API endpoint to stop object detection
    """
    global detection_active
    detection_active = False
    return jsonify({'status': 'success', 'message': 'Detection stopped'})

@app.route('/get_detections', methods=['GET'])
def get_detections():
    """
    API endpoint to retrieve current detections
    Returns JSON list of detected objects
    """
    return jsonify({'detections': last_detections})

@app.route('/speak_detections', methods=['POST'])
def speak_detections():
    """
    API endpoint to announce detected objects via TTS
    """
    if not last_detections:
        speak_text("No objects detected")
        return jsonify({'status': 'success', 'message': 'No objects to announce'})
    
    # Create announcement text
    object_names = [d['class'] for d in last_detections]
    unique_objects = list(set(object_names))
    
    if len(unique_objects) == 1:
        announcement = f"Detected {object_names.count(unique_objects[0])} {unique_objects[0]}"
    else:
        announcement = f"Detected {len(last_detections)} objects: " + ", ".join(unique_objects[:5])
    
    speak_text(announcement)
    return jsonify({'status': 'success', 'message': announcement})

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint for monitoring
    """
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'camera_active': camera is not None and camera.isOpened(),
        'detection_active': detection_active
    })

def cleanup():
    """
    Cleanup resources on application shutdown
    """
    global camera
    if camera is not None:
        camera.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    print("=" * 50)
    print("VisionAR - Accessibility Computer Vision System")
    print("=" * 50)
    
    # Initialize components
    print("\nInitializing components...")
    initialize_model()
    initialize_tts()
    
    print("\nStarting Flask server...")
    print("Access the application at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Run Flask application
        app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
    finally:
        cleanup()
