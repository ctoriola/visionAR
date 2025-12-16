# 🚀 VisionAR - Quick Start Guide

Get VisionAR up and running in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8 or higher installed
- ✅ A working webcam (built-in or USB)
- ✅ Modern web browser (Chrome, Firefox, Edge, Safari)
- ✅ Internet connection (for initial model download)

## Installation Steps

### 1️⃣ Open Terminal/Command Prompt

Navigate to the project directory:
```bash
cd c:\Users\TOG-M\CascadeProjects\windsurf-project
```

### 2️⃣ Create Virtual Environment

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

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** This will take 2-5 minutes depending on your internet speed.

### 4️⃣ Run the Application

**Option A: Using Python directly**
```bash
python app.py
```

**Option B: Using quick start script**

Windows:
```bash
run.bat
```

macOS/Linux:
```bash
chmod +x run.sh
./run.sh
```

### 5️⃣ Open Your Browser

Navigate to: **http://localhost:5000**

## First Time Usage

### Allow Camera Access
When prompted by your browser, click **"Allow"** to grant camera access.

### Start Detection
1. Click the **"Start Detection"** button (or press **S**)
2. Point your camera at objects
3. Watch as objects are detected in real-time!

### Try Audio Feedback
1. Click **"Announce Objects"** (or press **A**)
2. Listen to the detected objects being spoken

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| **S** | Start detection |
| **X** | Stop detection |
| **A** | Announce objects |
| **T** | Toggle settings |
| **H** | Show help |
| **Esc** | Close panels |

## Troubleshooting

### Camera Not Working?
1. Close other apps using the camera (Zoom, Teams, etc.)
2. Refresh the browser page
3. Check browser camera permissions
4. Try a different browser

### Model Download Failed?
Run this command manually:
```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

### TTS Not Working?
**Windows:** Usually works out of the box
**macOS:** Check System Preferences → Accessibility → Speech
**Linux:** Install espeak: `sudo apt-get install espeak`

### Slow Performance?
1. Close other applications
2. Reduce browser window size
3. Adjust confidence threshold in settings

## What Objects Can Be Detected?

VisionAR can detect 80 common objects including:

**People & Animals:**
- person, dog, cat, bird, horse, sheep, cow

**Vehicles:**
- car, truck, bus, motorcycle, bicycle, airplane, boat

**Indoor Objects:**
- chair, table, couch, bed, desk, laptop, keyboard, mouse, cell phone, book, clock, vase, scissors, teddy bear, toothbrush

**Kitchen Items:**
- bottle, cup, fork, knife, spoon, bowl, banana, apple, sandwich, orange, broccoli, carrot, pizza, donut, cake

**And many more!**

## Next Steps

### Explore Settings
Click **Settings** (or press **T**) to customize:
- Auto-announce new objects
- High contrast mode
- Large text mode
- Detection confidence threshold

### Test with Different Objects
Try pointing your camera at:
- Everyday items on your desk
- Fruits and vegetables
- Electronics and gadgets
- Furniture and household items

### Read Full Documentation
- **README.md** - Complete installation and usage guide
- **ARCHITECTURE.md** - Technical architecture details
- **config.py** - Configuration options

## Testing Without Web Interface

Want to test detection on images or video files?

```bash
# Test on webcam
python test_detection.py --mode webcam

# Test on an image
python test_detection.py --mode image --image path/to/image.jpg
```

## Common Use Cases

### 1. Accessibility Aid
Help visually impaired users identify objects around them with audio announcements.

### 2. Learning Tool
Teach children or students about object recognition and AI.

### 3. Inventory Management
Quickly identify and count items in a space.

### 4. Smart Home Integration
Integrate with home automation systems for context-aware actions.

## Performance Tips

### For Best Results:
- ✅ Good lighting conditions
- ✅ Objects clearly visible in frame
- ✅ Camera held steady
- ✅ Objects not too far from camera (1-3 meters optimal)

### For Faster Performance:
- Increase confidence threshold (Settings → 60-70%)
- Close unnecessary browser tabs
- Use a dedicated GPU if available

## Getting Help

### Check These Resources:
1. **README.md** - Detailed documentation
2. **ARCHITECTURE.md** - Technical details
3. **Code comments** - Inline explanations

### Common Questions:

**Q: How accurate is the detection?**
A: YOLOv8 Nano achieves ~45% mAP on COCO dataset. For better accuracy, use YOLOv8 Small or Medium (edit config.py).

**Q: Can I detect custom objects?**
A: Yes! You would need to train a custom YOLOv8 model on your dataset and update the MODEL_PATH in config.py.

**Q: Does it work offline?**
A: Yes! After the initial model download, everything runs locally without internet.

**Q: Can I use it on mobile?**
A: The web interface is responsive and works on mobile browsers, but performance may vary.

## What's Next?

### Customize Your Experience:
1. Edit `config.py` to change detection settings
2. Modify `static/styles.css` to customize appearance
3. Update `static/scripts.js` to add new features

### Contribute:
- Report bugs or issues
- Suggest new features
- Share your use cases
- Improve documentation

## System Requirements

### Minimum:
- CPU: Dual-core 2.0 GHz
- RAM: 4 GB
- Storage: 500 MB free space
- Camera: 640x480 @ 15fps

### Recommended:
- CPU: Quad-core 2.5 GHz or GPU
- RAM: 8 GB
- Storage: 1 GB free space
- Camera: 1280x720 @ 30fps

## Stopping the Application

Press **Ctrl+C** in the terminal where the app is running.

The application will gracefully shut down and release the camera.

## Uninstallation

To remove VisionAR:

1. Deactivate virtual environment:
   ```bash
   deactivate
   ```

2. Delete the project folder:
   ```bash
   # Be careful with this command!
   rm -rf c:\Users\TOG-M\CascadeProjects\windsurf-project
   ```

---

## 🎉 You're All Set!

Enjoy using VisionAR! If you encounter any issues, refer to the full README.md or check the troubleshooting section above.

**Happy detecting! 👁️✨**
