# VisionAR - Architecture Documentation

## System Overview

VisionAR is a full-stack web application that combines computer vision, augmented reality, and accessibility features to provide real-time object detection with audio feedback.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Browser (Client)                      │
├─────────────────────────────────────────────────────────────┤
│  HTML (index.html)                                          │
│  ├─ Semantic markup with ARIA labels                       │
│  ├─ Accessible form controls                               │
│  └─ Screen reader support                                  │
│                                                             │
│  CSS (styles.css)                                           │
│  ├─ Responsive design                                       │
│  ├─ High contrast mode                                      │
│  └─ Accessibility-first styling                            │
│                                                             │
│  JavaScript (scripts.js)                                    │
│  ├─ Event handling & keyboard shortcuts                    │
│  ├─ AR overlay rendering (Canvas API)                      │
│  ├─ Real-time detection updates (polling)                  │
│  └─ LocalStorage for settings persistence                  │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/WebSocket
┌─────────────────────────────────────────────────────────────┐
│                     Flask Server (Backend)                   │
├─────────────────────────────────────────────────────────────┤
│  app.py                                                     │
│  ├─ Route handlers (/start_detection, /stop_detection)     │
│  ├─ Video streaming endpoint (/video_feed)                 │
│  ├─ Detection API (/get_detections)                        │
│  └─ TTS endpoint (/speak_detections)                       │
│                                                             │
│  config.py                                                  │
│  └─ Centralized configuration management                   │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    Computer Vision Layer                     │
├─────────────────────────────────────────────────────────────┤
│  OpenCV                                                     │
│  ├─ Camera capture (cv2.VideoCapture)                      │
│  ├─ Frame processing                                        │
│  └─ Image encoding (JPEG)                                  │
│                                                             │
│  YOLOv8 (Ultralytics)                                       │
│  ├─ Object detection inference                             │
│  ├─ Bounding box generation                                │
│  └─ Confidence scoring                                     │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    Accessibility Layer                       │
├─────────────────────────────────────────────────────────────┤
│  pyttsx3 (Text-to-Speech)                                   │
│  ├─ Audio announcements                                     │
│  ├─ Voice synthesis                                         │
│  └─ Threaded execution                                      │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                      Hardware Layer                          │
├─────────────────────────────────────────────────────────────┤
│  Webcam → Video frames                                      │
│  Speakers → Audio output                                    │
│  GPU (optional) → Accelerated inference                     │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend (Client-Side)

#### HTML Structure (`templates/index.html`)
- **Semantic HTML5** - Proper use of header, main, footer, section elements
- **ARIA Attributes** - Labels, roles, live regions for screen readers
- **Keyboard Navigation** - Tab order, skip links, focus management
- **Responsive Layout** - Mobile-first design with viewport meta tag

#### CSS Styling (`static/styles.css`)
- **CSS Variables** - Centralized theming and easy customization
- **Accessibility Features**:
  - High contrast mode toggle
  - Large text mode
  - Focus indicators (3px outline)
  - Minimum touch target size (44px)
- **Responsive Grid** - CSS Grid and Flexbox for layout
- **Animations** - Smooth transitions with reduced motion support

#### JavaScript Logic (`static/scripts.js`)
- **State Management** - Global AppState object
- **Event Handling** - Button clicks, keyboard shortcuts
- **API Communication** - Fetch API for backend requests
- **AR Overlay** - Canvas 2D rendering for visual effects
- **Settings Persistence** - LocalStorage for user preferences
- **Polling Mechanism** - 500ms interval for detection updates

### 2. Backend (Server-Side)

#### Flask Application (`app.py`)

**Core Functions:**

1. **Video Streaming**
   ```python
   def generate_frames():
       # Captures frames from webcam
       # Runs YOLO detection
       # Encodes as JPEG
       # Yields as MJPEG stream
   ```

2. **Object Detection**
   ```python
   def detect_objects(frame):
       # Runs YOLO inference
       # Extracts bounding boxes
       # Annotates frame
       # Returns detections list
   ```

3. **Text-to-Speech**
   ```python
   def speak_text(text):
       # Threaded TTS execution
       # Non-blocking audio output
   ```

**API Endpoints:**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Serve main HTML page |
| `/video_feed` | GET | Stream MJPEG video |
| `/start_detection` | POST | Enable object detection |
| `/stop_detection` | POST | Disable object detection |
| `/get_detections` | GET | Retrieve current detections |
| `/speak_detections` | POST | Announce objects via TTS |
| `/health` | GET | Health check endpoint |

#### Configuration (`config.py`)

**Configuration Classes:**
- `Config` - Base Flask configuration
- `DetectionConfig` - YOLO model settings
- `TTSConfig` - Text-to-speech parameters
- `AccessibilityConfig` - UI accessibility options
- `LoggingConfig` - Logging settings
- `PerformanceConfig` - Optimization parameters

### 3. Computer Vision Pipeline

#### Frame Processing Flow

```
1. Camera Capture
   ↓
2. Frame Acquisition (640x480 @ 30fps)
   ↓
3. YOLO Inference (YOLOv8 Nano)
   ↓
4. Non-Maximum Suppression (NMS)
   ↓
5. Bounding Box Extraction
   ↓
6. Frame Annotation (OpenCV)
   ↓
7. JPEG Encoding
   ↓
8. HTTP Streaming (MJPEG)
```

#### YOLO Detection Process

1. **Input**: RGB image (640x480)
2. **Preprocessing**: Resize, normalize, convert to tensor
3. **Inference**: Forward pass through neural network
4. **Postprocessing**: 
   - Apply confidence threshold (0.5)
   - Non-maximum suppression (IOU 0.45)
   - Extract class labels and bounding boxes
5. **Output**: List of detections with coordinates

### 4. Accessibility Features

#### Keyboard Shortcuts
- Implemented in JavaScript event listener
- Prevents default browser behavior
- Announces actions to screen readers

#### Screen Reader Support
- ARIA live regions for dynamic content
- Role attributes for semantic meaning
- Alt text for images
- Label associations for form controls

#### Visual Accessibility
- 4.5:1 contrast ratio (WCAG AA)
- Scalable text (rem units)
- Focus indicators on all interactive elements
- No reliance on color alone

#### Audio Feedback
- Text-to-speech for object announcements
- Non-blocking threaded execution
- Configurable speech rate and volume

## Data Flow

### Detection Flow

```
User clicks "Start Detection"
    ↓
JavaScript sends POST to /start_detection
    ↓
Flask sets detection_active = True
    ↓
generate_frames() starts processing
    ↓
For each frame:
    - Capture from camera
    - Run YOLO detection
    - Annotate frame
    - Encode as JPEG
    - Stream to browser
    ↓
JavaScript polls /get_detections every 500ms
    ↓
Flask returns current detections as JSON
    ↓
JavaScript updates UI:
    - Object count
    - Detections list
    - AR overlay
```

### TTS Flow

```
User clicks "Announce Objects" or presses 'A'
    ↓
JavaScript sends POST to /speak_detections
    ↓
Flask retrieves last_detections
    ↓
Formats announcement text
    ↓
Spawns TTS thread
    ↓
pyttsx3 synthesizes speech
    ↓
Audio plays through speakers
    ↓
Thread completes (non-blocking)
```

## Performance Considerations

### Optimization Strategies

1. **Model Selection**
   - YOLOv8 Nano (~6MB) for speed
   - Can upgrade to YOLOv8 Small/Medium for accuracy

2. **Frame Processing**
   - Process every frame (can skip frames if needed)
   - Resize to 640x480 for consistent performance
   - Use GPU acceleration if available

3. **Threading**
   - TTS runs in separate thread
   - Flask uses threaded mode
   - Non-blocking I/O operations

4. **Caching**
   - Store last detections in memory
   - Avoid redundant processing
   - LocalStorage for settings

### Performance Metrics

| Metric | Target | Typical |
|--------|--------|---------|
| FPS | 30 | 20-30 |
| Latency | <100ms | 50-80ms |
| Detection Time | <50ms | 30-40ms |
| Memory Usage | <500MB | 300-400MB |

## Security Considerations

### Current Implementation
- **Local-only** - Runs on localhost by default
- **No data storage** - Frames not saved
- **No external requests** - All processing local
- **Camera permissions** - Browser-controlled

### Production Recommendations
1. **HTTPS Required** - For camera access on non-localhost
2. **Authentication** - Add user login if deploying publicly
3. **Rate Limiting** - Prevent API abuse
4. **Input Validation** - Sanitize all user inputs
5. **CORS Configuration** - Restrict allowed origins

## Scalability

### Current Limitations
- Single camera per instance
- Single user per instance
- CPU/GPU bound for detection
- No distributed processing

### Scaling Options
1. **Horizontal Scaling**
   - Deploy multiple instances
   - Load balancer for distribution
   - Shared detection service

2. **Vertical Scaling**
   - More powerful GPU
   - Larger YOLO model
   - Higher resolution processing

3. **Cloud Deployment**
   - AWS/Azure/GCP hosting
   - GPU instances (p2, p3)
   - CDN for static assets

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock camera and model
- Validate detection logic

### Integration Tests
- Test API endpoints
- Verify video streaming
- Check TTS functionality

### Accessibility Tests
- Screen reader compatibility
- Keyboard navigation
- Color contrast validation
- WCAG 2.1 compliance

### Performance Tests
- FPS measurement
- Latency testing
- Memory profiling
- Load testing

## Future Enhancements

### Planned Features
1. **Multi-language Support** - i18n for UI and TTS
2. **Custom Models** - Train on specific objects
3. **Recording** - Save detection sessions
4. **Analytics** - Track detection statistics
5. **Mobile App** - Native iOS/Android versions
6. **Cloud Sync** - Settings across devices
7. **Collaborative Mode** - Multiple users
8. **Advanced AR** - 3D overlays with Three.js

### Technical Improvements
1. **WebSocket** - Replace polling with real-time updates
2. **WebRTC** - Direct peer-to-peer video
3. **Service Workers** - Offline functionality
4. **Progressive Web App** - Installable application
5. **Database** - Store detection history
6. **API Documentation** - OpenAPI/Swagger spec

## Deployment Guide

### Development
```bash
python app.py
# Access at http://localhost:5000
```

### Production (Linux)
```bash
# Install dependencies
pip install -r requirements.txt gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or with systemd service
sudo systemctl start visionar
```

### Docker (Optional)
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## Troubleshooting

### Common Issues

1. **Camera not detected**
   - Check camera permissions
   - Try different camera index (0, 1, 2)
   - Ensure no other app is using camera

2. **Slow performance**
   - Reduce video resolution
   - Increase confidence threshold
   - Use GPU acceleration

3. **TTS not working**
   - Install system TTS engines
   - Check audio output device
   - Verify pyttsx3 installation

## References

- [YOLOv8 Documentation](https://docs.ultralytics.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)

---

**Last Updated:** 2024
**Version:** 1.0.0
