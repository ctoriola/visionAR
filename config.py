"""
VisionAR Configuration File
Centralized configuration for the application
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Flask Configuration
class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = False
    TESTING = False
    
    # Server settings
    HOST = '0.0.0.0'
    PORT = 5000
    
    # CORS settings
    CORS_ORIGINS = ['http://localhost:5000', 'http://127.0.0.1:5000']

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    ENV = 'development'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    ENV = 'production'
    # In production, set SECRET_KEY via environment variable

# Object Detection Configuration
class DetectionConfig:
    """Object detection model configuration"""
    
    # Model settings
    MODEL_NAME = 'yolov8n.pt'  # Options: yolov8n, yolov8s, yolov8m, yolov8l, yolov8x
    MODEL_PATH = BASE_DIR / MODEL_NAME
    
    # Detection parameters
    CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence score (0.0 to 1.0)
    IOU_THRESHOLD = 0.45        # Intersection over Union threshold for NMS
    MAX_DETECTIONS = 100        # Maximum number of detections per frame
    
    # Video settings
    FRAME_WIDTH = 640
    FRAME_HEIGHT = 480
    FPS = 30
    
    # Camera settings
    CAMERA_INDEX = 0            # Default camera (try 0, 1, 2 if not working)
    CAMERA_BACKEND = None       # None for auto, or cv2.CAP_DSHOW, cv2.CAP_MSMF, etc.
    
    # Performance settings
    USE_GPU = True              # Use GPU if available (CUDA)
    HALF_PRECISION = False      # Use FP16 for faster inference (requires GPU)
    
    # Object classes to detect (None = all classes, or list specific classes)
    CLASSES_FILTER = None       # Example: ['person', 'car', 'dog']
    
    # Visualization settings
    BOX_THICKNESS = 2
    FONT_SCALE = 0.6
    FONT_THICKNESS = 2
    BOX_COLOR = (0, 255, 0)     # Green in BGR
    TEXT_COLOR = (0, 0, 0)      # Black in BGR
    TEXT_BG_COLOR = (0, 255, 0) # Green in BGR

# Text-to-Speech Configuration
class TTSConfig:
    """Text-to-speech configuration"""
    
    # TTS Engine settings
    ENGINE = 'pyttsx3'          # Options: 'pyttsx3', 'gtts'
    
    # Voice settings
    RATE = 150                  # Speech rate (words per minute)
    VOLUME = 0.9                # Volume level (0.0 to 1.0)
    
    # Language settings
    LANGUAGE = 'en'             # Language code (en, es, fr, de, etc.)
    
    # Announcement settings
    ANNOUNCE_DELAY = 2.0        # Seconds between auto-announcements
    MAX_OBJECTS_TO_ANNOUNCE = 5 # Maximum objects to announce at once

# Accessibility Configuration
class AccessibilityConfig:
    """Accessibility features configuration"""
    
    # Default settings
    HIGH_CONTRAST_DEFAULT = False
    LARGE_TEXT_DEFAULT = False
    AUTO_ANNOUNCE_DEFAULT = False
    
    # Keyboard shortcuts
    SHORTCUTS = {
        'start_detection': 's',
        'stop_detection': 'x',
        'announce_objects': 'a',
        'toggle_settings': 't',
        'toggle_help': 'h',
        'close_panels': 'escape'
    }
    
    # UI settings
    MIN_BUTTON_SIZE = 44        # Minimum touch target size (pixels)
    FOCUS_OUTLINE_WIDTH = 3     # Focus indicator width (pixels)
    
    # Screen reader settings
    LIVE_REGION_DELAY = 500     # Milliseconds before announcing changes

# Logging Configuration
class LoggingConfig:
    """Logging configuration"""
    
    LOG_LEVEL = 'INFO'          # DEBUG, INFO, WARNING, ERROR, CRITICAL
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    LOG_FILE = BASE_DIR / 'visionar.log'
    
    # Enable/disable logging
    ENABLE_FILE_LOGGING = True
    ENABLE_CONSOLE_LOGGING = True

# Performance Configuration
class PerformanceConfig:
    """Performance optimization settings"""
    
    # Threading
    THREADED = True
    WORKERS = 4
    
    # Caching
    CACHE_DETECTIONS = True
    CACHE_TIMEOUT = 1.0         # Seconds
    
    # Frame processing
    SKIP_FRAMES = 0             # Process every Nth frame (0 = process all)
    
    # Memory management
    MAX_FRAME_BUFFER = 10       # Maximum frames to keep in memory

# Export configuration based on environment
def get_config():
    """Get configuration based on environment"""
    env = os.environ.get('FLASK_ENV', 'development')
    
    if env == 'production':
        return ProductionConfig
    elif env == 'testing':
        return Config
    else:
        return DevelopmentConfig

# Configuration dictionary for easy access
CONFIG = {
    'flask': get_config(),
    'detection': DetectionConfig,
    'tts': TTSConfig,
    'accessibility': AccessibilityConfig,
    'logging': LoggingConfig,
    'performance': PerformanceConfig
}
