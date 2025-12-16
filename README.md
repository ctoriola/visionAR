# 👁️ VisionAR - Accessible Computer Vision with Augmented Reality

**VisionAR** is an accessibility-focused web application that combines real-time object detection with augmented reality overlays. Built with Flask, OpenCV, and YOLOv8, it provides an intuitive interface for visually impaired users and anyone who needs real-time object recognition with audio feedback.

## ✨ Features

### Core Functionality
- 🎥 **Real-time Object Detection** - Uses YOLOv8 Nano for fast, accurate object recognition
- 🎨 **AR-Style Overlay** - Futuristic augmented reality visualization with corner markers and connecting lines
- 🔊 **Text-to-Speech** - Audio announcements of detected objects using pyttsx3
- 📹 **Live Video Streaming** - MJPEG streaming from your webcam to the browser
- ⚡ **Lightweight & Fast** - Optimized for performance with minimal dependencies

### Accessibility Features
- ♿ **Accessibility-First Design** - WCAG 2.1 compliant interface
- ⌨️ **Keyboard Shortcuts** - Full keyboard navigation support
- 🔤 **Large Buttons** - Easy-to-click controls with clear labels
- 🎨 **High Contrast Mode** - Enhanced visibility for low vision users
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🔊 **Screen Reader Support** - ARIA labels and live regions
- 🎯 **Auto-Announce** - Optional automatic announcements for new objects
- 📏 **Adjustable Text Size** - Extra large text mode available

## 🏗️ Project Structure

```
windsurf-project/
├── app.py                  # Flask backend with object detection
├── requirements.txt        # Python dependencies
├── config.py              # Configuration settings
├── templates/
│   └── index.html         # Main HTML interface
├── static/
│   ├── scripts.js         # Client-side JavaScript with AR overlay
│   └── styles.css         # Accessible CSS styling
└── README.md              # This file
```

## 📋 Prerequisites

- **Python 3.8+** (Python 3.9 or 3.10 recommended)
- **Webcam** - Built-in or external USB camera
- **Modern Web Browser** - Chrome, Firefox, Edge, or Safari
- **Operating System** - Windows, macOS, or Linux

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd c:\Users\TOG-M\CascadeProjects\windsurf-project
```

### Step 2: Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** The first time you run the application, YOLOv8 Nano model (~6MB) will be automatically downloaded.

### Step 4: Verify Installation

Check that all packages are installed correctly:

```bash
pip list
```

You should see Flask, opencv-python, ultralytics, pyttsx3, and other dependencies listed.

## 🎮 Running the Application

### Start the Flask Server

```bash
python app.py
```

You should see output similar to:

```
==================================================
VisionAR - Accessibility Computer Vision System
==================================================

Initializing components...
Loading YOLO model...
Model loaded successfully!
TTS engine initialized successfully!

Starting Flask server...
Access the application at: http://localhost:5000
Press Ctrl+C to stop the server
==================================================
```

### Access the Web Interface

1. Open your web browser
2. Navigate to: **http://localhost:5000**
3. Allow camera access when prompted
4. Click "Start Detection" or press **S** to begin

## 🎯 Usage Guide

### Basic Controls

| Button | Keyboard | Function |
|--------|----------|----------|
| Start Detection | `S` | Begin real-time object detection |
| Stop Detection | `X` | Stop object detection |
| Announce Objects | `A` | Speak detected objects aloud |
| Settings | `T` | Toggle settings panel |
| Help | `H` | Show keyboard shortcuts |

### Settings Options

1. **Auto-announce new objects** - Automatically speak when new objects appear
2. **High contrast mode** - Increase contrast for better visibility
3. **Extra large text** - Enlarge all text in the interface
4. **Confidence threshold** - Adjust detection sensitivity (10-90%)

### How Object Detection Works

1. **Camera Feed** - Your webcam captures live video
2. **YOLO Processing** - Each frame is analyzed by YOLOv8 Nano model
3. **Detection** - Objects are identified with confidence scores
4. **AR Overlay** - Bounding boxes and labels are drawn on the video
5. **Audio Feedback** - Detected objects can be announced via TTS

### Detected Object Classes

YOLOv8 can detect 80 common objects including:
- **People** - person
- **Vehicles** - car, truck, bus, bicycle, motorcycle
- **Animals** - dog, cat, bird, horse
- **Household Items** - chair, table, cup, bottle, book
- **Electronics** - laptop, keyboard, mouse, cell phone, TV
- And many more!

## 🔧 Configuration

### Adjusting Detection Settings

Edit `app.py` to modify these parameters:

```python
# Configuration
CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence (0.1 to 0.9)
MODEL_PATH = "yolov8n.pt"  # Model file (yolov8n, yolov8s, yolov8m)
FRAME_WIDTH = 640          # Video width in pixels
FRAME_HEIGHT = 480         # Video height in pixels
```

### Using Different YOLO Models

For better accuracy (but slower performance), you can use larger models:

```python
MODEL_PATH = "yolov8s.pt"  # Small model (~22MB)
MODEL_PATH = "yolov8m.pt"  # Medium model (~52MB)
```

### Changing TTS Voice

Modify the TTS settings in `app.py`:

```python
tts_engine.setProperty('rate', 150)    # Speed (100-200)
tts_engine.setProperty('volume', 0.9)  # Volume (0.0-1.0)
```

## 🛠️ Troubleshooting

### Camera Not Working

**Problem:** Video feed shows black screen or "Failed to open camera"

**Solutions:**
1. Check if another application is using the camera
2. Grant camera permissions in your browser
3. Try a different camera index in `app.py`:
   ```python
   camera = cv2.VideoCapture(1)  # Try 0, 1, or 2
   ```

### Model Download Issues

**Problem:** Model fails to download automatically

**Solution:** Manually download the model:
```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

### TTS Not Working

**Problem:** No audio when clicking "Announce Objects"

**Solutions:**
1. **Windows:** Ensure SAPI5 voices are installed
2. **macOS:** Check System Preferences > Accessibility > Speech
3. **Linux:** Install espeak: `sudo apt-get install espeak`

### Performance Issues

**Problem:** Slow or laggy detection

**Solutions:**
1. Reduce video resolution in `app.py`
2. Increase confidence threshold to reduce detections
3. Close other resource-intensive applications
4. Use a more powerful GPU if available

### Port Already in Use

**Problem:** Error "Address already in use"

**Solution:** Change the port in `app.py`:
```python
app.run(host='0.0.0.0', port=5001, debug=False)
```

## 📚 Technical Details

### Backend Architecture

- **Flask** - Web framework for routing and video streaming
- **OpenCV** - Video capture and image processing
- **Ultralytics YOLOv8** - State-of-the-art object detection
- **pyttsx3** - Offline text-to-speech engine
- **NumPy** - Numerical operations for image arrays

### Frontend Architecture

- **Vanilla JavaScript** - No frameworks for lightweight performance
- **HTML5 Canvas** - AR overlay rendering
- **CSS Grid & Flexbox** - Responsive layout
- **ARIA Attributes** - Screen reader accessibility
- **LocalStorage** - Persistent user settings

### Video Streaming

The application uses **Motion JPEG (MJPEG)** streaming:
1. Backend captures frames from webcam
2. YOLO processes each frame
3. Annotated frames are encoded as JPEG
4. Frames are streamed as multipart HTTP response
5. Browser displays continuous video feed

### Object Detection Pipeline

```
Camera → OpenCV Capture → YOLO Inference → Bounding Boxes → 
Annotation → JPEG Encoding → HTTP Stream → Browser Display
```

## 🎨 Customization

### Changing Colors

Edit CSS variables in `static/styles.css`:

```css
:root {
    --primary-color: #4CAF50;  /* Change to your preferred color */
    --success-color: #4CAF50;
    --danger-color: #f44336;
}
```

### Adding Custom Objects

To detect custom objects, you would need to:
1. Train a custom YOLOv8 model on your dataset
2. Replace `MODEL_PATH` with your custom model
3. Update object class names in the code

### Modifying AR Overlay

Edit the `updateAROverlay()` function in `static/scripts.js` to customize:
- Corner marker style and size
- Line colors and thickness
- Additional visual effects
- Animation patterns

## 🔒 Security Considerations

- **Camera Access** - Only accessible from localhost by default
- **No Data Storage** - Video frames are not saved or transmitted
- **Local Processing** - All detection happens on your machine
- **HTTPS** - For production, use HTTPS with proper certificates

## 🚀 Deployment (Optional)

To deploy VisionAR on a server:

1. **Use a production WSGI server:**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Set up HTTPS** (required for camera access on non-localhost)

3. **Configure firewall** to allow port 5000

4. **Use a reverse proxy** (nginx or Apache) for better performance

## 📄 License

This project is provided as-is for educational and accessibility purposes.

## 🤝 Contributing

Suggestions for improvements:
- Additional accessibility features
- Support for more languages
- Mobile app version
- Cloud deployment guide
- Custom model training tutorial

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review the code comments for implementation details
3. Test with different cameras and browsers

## 🙏 Acknowledgments

- **Ultralytics** - YOLOv8 object detection framework
- **Flask** - Lightweight web framework
- **OpenCV** - Computer vision library
- **Accessibility Community** - For design guidelines and best practices

---

**Built with ❤️ for accessibility and inclusion**

*VisionAR - Making computer vision accessible to everyone*
