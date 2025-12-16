"""
VisionAR - Test Detection Script
Test object detection on a single image or video file
This script demonstrates how to use YOLO for inference without the web interface
"""

import cv2
import numpy as np
from ultralytics import YOLO
import argparse
import sys
from pathlib import Path

def test_image_detection(image_path, model_path='yolov8n.pt', confidence=0.5):
    """
    Test object detection on a single image
    
    Args:
        image_path: Path to input image
        model_path: Path to YOLO model
        confidence: Confidence threshold for detection
    """
    print(f"Loading model: {model_path}")
    model = YOLO(model_path)
    
    print(f"Reading image: {image_path}")
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Could not read image from {image_path}")
        return
    
    print("Running inference...")
    results = model(image, conf=confidence, verbose=True)
    
    # Process results
    detections = []
    for result in results:
        boxes = result.boxes
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            conf = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            
            detections.append({
                'class': class_name,
                'confidence': conf,
                'bbox': [int(x1), int(y1), int(x2), int(y2)]
            })
            
            # Draw on image
            cv2.rectangle(image, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
            label = f"{class_name}: {conf:.2f}"
            cv2.putText(image, label, (int(x1), int(y1) - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    # Print results
    print(f"\nDetected {len(detections)} objects:")
    for det in detections:
        print(f"  - {det['class']}: {det['confidence']:.2%}")
    
    # Save result
    output_path = Path(image_path).stem + "_detected.jpg"
    cv2.imwrite(output_path, image)
    print(f"\nResult saved to: {output_path}")
    
    # Display result
    print("\nDisplaying result (press any key to close)...")
    cv2.imshow('Detection Result', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def test_webcam_detection(model_path='yolov8n.pt', confidence=0.5, camera_index=0):
    """
    Test object detection on webcam feed
    
    Args:
        model_path: Path to YOLO model
        confidence: Confidence threshold for detection
        camera_index: Camera device index
    """
    print(f"Loading model: {model_path}")
    model = YOLO(model_path)
    
    print(f"Opening camera {camera_index}...")
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        print(f"Error: Could not open camera {camera_index}")
        return
    
    print("Starting detection (press 'q' to quit)...")
    
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Run detection every frame
        results = model(frame, conf=confidence, verbose=False)
        
        # Draw results
        for result in results:
            boxes = result.boxes
            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                conf = float(box.conf[0])
                class_id = int(box.cls[0])
                class_name = model.names[class_id]
                
                # Draw bounding box
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                
                # Draw label
                label = f"{class_name}: {conf:.2f}"
                (label_width, label_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                )
                cv2.rectangle(frame,
                            (int(x1), int(y1) - label_height - 10),
                            (int(x1) + label_width, int(y1)),
                            (0, 255, 0), -1)
                cv2.putText(frame, label, (int(x1), int(y1) - 5),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        
        # Display FPS
        frame_count += 1
        cv2.putText(frame, f"Frame: {frame_count}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Show frame
        cv2.imshow('Webcam Detection (Press Q to quit)', frame)
        
        # Check for quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print(f"\nProcessed {frame_count} frames")

def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(description='VisionAR - Test Object Detection')
    parser.add_argument('--mode', type=str, choices=['image', 'webcam'], default='webcam',
                       help='Detection mode: image or webcam')
    parser.add_argument('--image', type=str, help='Path to input image (for image mode)')
    parser.add_argument('--model', type=str, default='yolov8n.pt',
                       help='YOLO model path (default: yolov8n.pt)')
    parser.add_argument('--confidence', type=float, default=0.5,
                       help='Confidence threshold (default: 0.5)')
    parser.add_argument('--camera', type=int, default=0,
                       help='Camera index (default: 0)')
    
    args = parser.parse_args()
    
    print("=" * 50)
    print("VisionAR - Object Detection Test")
    print("=" * 50)
    print()
    
    if args.mode == 'image':
        if not args.image:
            print("Error: --image argument required for image mode")
            sys.exit(1)
        test_image_detection(args.image, args.model, args.confidence)
    else:
        test_webcam_detection(args.model, args.confidence, args.camera)

if __name__ == '__main__':
    main()
