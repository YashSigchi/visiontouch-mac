import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from config import Config

class HandTracker:
    def __init__(self, max_num_hands=2, min_detection_confidence=Config.MIN_DETECTION_CONFIDENCE, min_tracking_confidence=Config.MIN_TRACKING_CONFIDENCE):
        # We assume hand_landmarker.task is located in the assets folder
        base_options = python.BaseOptions(model_asset_path='assets/hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=max_num_hands,
            min_hand_detection_confidence=min_detection_confidence,
            min_hand_presence_confidence=min_tracking_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        self.detector = vision.HandLandmarker.create_from_options(options)
        
        self.HAND_CONNECTIONS = vision.HandLandmarksConnections.HAND_CONNECTIONS

    def process_frame(self, frame):
        """
        Converts frame to RGB and processes it with MediaPipe.
        Returns the processed results.
        """
        # Convert BGR (OpenCV) to RGB (MediaPipe)
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
        
        results = self.detector.detect(mp_image)
        return results

    def get_bounding_box(self, hand_landmarks_list, img_w, img_h):
        """
        Calculates a bounding box around the hand.
        """
        x_min, y_min = img_w, img_h
        x_max, y_max = 0, 0
        
        for lm in hand_landmarks_list:
            x, y = int(lm.x * img_w), int(lm.y * img_h)
            if x < x_min: x_min = x
            if x > x_max: x_max = x
            if y < y_min: y_min = y
            if y > y_max: y_max = y
            
        # Add padding
        padding = 20
        x_min = max(0, x_min - padding)
        y_min = max(0, y_min - padding)
        x_max = min(img_w, x_max + padding)
        y_max = min(img_h, y_max + padding)
        
        return (x_min, y_min, x_max, y_max)
