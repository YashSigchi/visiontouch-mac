import pyautogui

# System Configuration
# Disable PyAutoGUI fail-safe (which triggers when mouse goes to a corner)
# We disable this to prevent crashes when our gestures push the cursor to the edge.
pyautogui.FAILSAFE = False

class Config:
    # Camera settings
    CAMERA_INDEX = 0
    CAMERA_WIDTH = 1280
    CAMERA_HEIGHT = 720
    FPS_TARGET = 30
    
    # Screen mapping
    # Determine screen size
    SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()
    
    # A mapping frame inside the camera feed to allow reaching the screen edges easily
    # Values are relative to CAMERA_WIDTH and CAMERA_HEIGHT
    FRAME_MARGIN_X = int(CAMERA_WIDTH * 0.15)
    FRAME_MARGIN_Y = int(CAMERA_HEIGHT * 0.15)
    
    # Hand tracking confidence thresholds
    MIN_DETECTION_CONFIDENCE = 0.7
    MIN_TRACKING_CONFIDENCE = 0.7
    
    # Gesture thresholds
    PINCH_THRESHOLD = 0.05      # Distance ratio between thumb and index/middle finger
    DRAG_THRESHOLD = 0.04       # Distance ratio to maintain drag
    CLICK_COOLDOWN = 0.3        # Seconds between allowed clicks
    DOUBLE_CLICK_TIME = 0.4     # Max time between pinches for double click
    
    # Smoothing factors (Lower = smoother but more lag)
    SMOOTHING_FACTOR = 0.4 
    
    # Scroll settings
    SCROLL_SENSITIVITY = 40
    SCROLL_DEADZONE = 0.02
    
    # Volume and Brightness Settings
    MIN_VOL_DIST = 0.05
    MAX_VOL_DIST = 0.25
    MIN_BRIGHTNESS_DIST = 0.05
    MAX_BRIGHTNESS_DIST = 0.25
    
    # UI Settings
    UI_COLOR = (255, 200, 0)      # BGR for OpenCV
    TEXT_COLOR = (255, 255, 255)
    FONT_SCALE = 0.7
    THICKNESS = 2
