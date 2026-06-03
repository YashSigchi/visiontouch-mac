import cv2
from config import Config
import numpy as np

def draw_landmarks(image, landmarks_list, connections):
    """
    Draws hand landmarks on the image manually using cv2.
    """
    h, w, _ = image.shape
    
    # Draw connections
    for connection in connections:
        # Depending on the version, connections might be a tuple or object
        if hasattr(connection, 'start'):
            start_idx = connection.start
            end_idx = connection.end
        else:
            start_idx = connection[0]
            end_idx = connection[1]
            
        x1, y1 = int(landmarks_list[start_idx].x * w), int(landmarks_list[start_idx].y * h)
        x2, y2 = int(landmarks_list[end_idx].x * w), int(landmarks_list[end_idx].y * h)
        
        cv2.line(image, (x1, y1), (x2, y2), (255, 255, 255), 2)
        
    # Draw points
    for lm in landmarks_list:
        x, y = int(lm.x * w), int(lm.y * h)
        cv2.circle(image, (x, y), 5, (0, 0, 255), cv2.FILLED)

def draw_ui_overlay(image, fps, gesture_name, volume=None, brightness=None, tracking_status="Active"):
    """
    Draws the on-screen UI overlay (FPS, Gesture, Volume/Brightness bars).
    """
    # Draw FPS
    cv2.putText(image, f'FPS: {int(fps)}', (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, Config.FONT_SCALE, Config.UI_COLOR, Config.THICKNESS)
    
    # Draw Tracking Status
    status_color = (0, 255, 0) if tracking_status == "Active" else (0, 0, 255)
    cv2.putText(image, f'Status: {tracking_status}', (10, 60), 
                cv2.FONT_HERSHEY_SIMPLEX, Config.FONT_SCALE, status_color, Config.THICKNESS)
    
    # Draw Gesture
    cv2.putText(image, f'Gesture: {gesture_name}', (10, 90), 
                cv2.FONT_HERSHEY_SIMPLEX, Config.FONT_SCALE, Config.TEXT_COLOR, Config.THICKNESS)
    
    # Draw Volume Bar
    if volume is not None:
        cv2.putText(image, f'Vol: {int(volume)}%', (10, 150), 
                    cv2.FONT_HERSHEY_SIMPLEX, Config.FONT_SCALE, Config.UI_COLOR, Config.THICKNESS)
        cv2.rectangle(image, (10, 160), (30, 360), (200, 200, 200), 2)
        bar_y = int(np.interp(volume, [0, 100], [360, 160]))
        cv2.rectangle(image, (10, bar_y), (30, 360), Config.UI_COLOR, cv2.FILLED)

    # Draw Brightness Bar
    if brightness is not None:
        h, w, _ = image.shape
        start_x = w - 60
        cv2.putText(image, f'Brt: {int(brightness)}%', (start_x, 150), 
                    cv2.FONT_HERSHEY_SIMPLEX, Config.FONT_SCALE, Config.UI_COLOR, Config.THICKNESS)
        cv2.rectangle(image, (start_x, 160), (start_x + 20, 360), (200, 200, 200), 2)
        bar_y = int(np.interp(brightness, [0, 100], [360, 160]))
        cv2.rectangle(image, (start_x, bar_y), (start_x + 20, 360), Config.UI_COLOR, cv2.FILLED)

def draw_bounding_box(image, bbox):
    """
    Draws a bounding box around the hand.
    bbox: tuple (x_min, y_min, x_max, y_max)
    """
    if bbox:
        cv2.rectangle(image, (bbox[0], bbox[1]), (bbox[2], bbox[3]), Config.UI_COLOR, 2)
