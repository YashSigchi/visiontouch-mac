import time
from config import Config
from core.mouse_controller import MouseController
from core.scroll_controller import ScrollController
from core.volume_controller import VolumeController
from core.brightness_controller import BrightnessController
from core.app_launcher import AppLauncher
from utils.macos_utils import (
    take_screenshot, open_mission_control, trigger_app_switcher, 
    lock_screen, zoom_in, zoom_out
)
from utils.logger import logger
from utils.math_utils import calculate_distance

class GestureActions:
    def __init__(self):
        self.mouse = MouseController()
        self.scroll = ScrollController()
        self.volume = VolumeController()
        self.brightness = BrightnessController()
        self.launcher = AppLauncher()
        
        # Double click & Drag tracking
        self.last_pinch_time = 0
        self.pinch_count = 0
        self.is_pinching = False
        self.drag_started = False
        
        # Zoom tracking
        self.last_zoom_dist = None
        self.last_zoom_time = 0
        
        # App Switcher tracking
        self.app_switcher_x = None
        
        # Chrome / Peace Sign tracking
        self.two_finger_start_time = 0

    def process(self, gesture, aux_data, hand_landmarks, 
                secondary_gesture, secondary_aux_data, secondary_hand_landmarks,
                img_w, img_h):
        
        vol_level = None
        brt_level = None
        current_gesture_str = gesture
        
        current_time = time.time()
        
        # Multi-hand gestures
        if secondary_hand_landmarks is not None:
            # Clap Detection for Screenshot
            if gesture == "Open_Palm" and secondary_gesture == "Open_Palm":
                # Calculate distance between hands (Middle Finger MCP)
                p1 = (hand_landmarks[9].x, hand_landmarks[9].y)
                p2 = (secondary_hand_landmarks[9].x, secondary_hand_landmarks[9].y)
                hands_dist = calculate_distance(p1, p2)
                
                # If hands are extremely close
                if hands_dist < 0.15:
                    if current_time - self.launcher.last_launch_time > 2.0:
                        current_gesture_str = "Clap Screenshot"
                        take_screenshot()
                        self.launcher.last_launch_time = current_time
                    return current_gesture_str, None, None, "Active"

        # Key coordinates
        index_tip = hand_landmarks[8]
        cam_x = int(index_tip.x * img_w)
        cam_y = int(index_tip.y * img_h)

        # Distances
        thumb_index_dist = aux_data.get('thumb_index_dist', 1.0)
        thumb_middle_dist = aux_data.get('thumb_middle_dist', 1.0)

        # Reset states for specific gestures when they are no longer detected
        if gesture != "Two_Fingers_Up":
            self.scroll.reset()
            self.two_finger_start_time = 0
            
        if gesture != "Three_Fingers_Up":
            self.volume.reset()
            
        if gesture != "Four_Fingers_Up":
            self.app_switcher_x = None
            
        if gesture != "L_Sign":
            self.last_zoom_dist = None

        is_pinching_index = (gesture == "Pinch_Index")

        # Cursor Movement, Clicking, and Zooming
        if gesture in ["Index_Up", "L_Sign", "Pinch_Index"]:
            if is_pinching_index:
                # Pinch logic (Click, Double Click, Drag)
                if not self.is_pinching:
                    self.is_pinching = True
                    # Check for double click
                    if current_time - self.last_pinch_time < Config.DOUBLE_CLICK_TIME:
                        self.pinch_count += 1
                    else:
                        self.pinch_count = 1
                    
                    self.last_pinch_time = current_time
                    
                    if self.pinch_count == 2:
                        current_gesture_str = "Double Click"
                        self.mouse.double_click()
                        self.pinch_count = 0
                    else:
                        current_gesture_str = "Left Click"
                        self.mouse.left_click()
                else:
                    # Holding pinch (Drag)
                    if thumb_index_dist < Config.DRAG_THRESHOLD:
                        current_gesture_str = "Drag"
                        self.drag_started = True
                        self.mouse.drag(cam_x, cam_y)
            else:
                # Not pinching, just Index Up or L-Sign
                current_gesture_str = "Move Cursor"
                self.mouse.move(cam_x, cam_y)
                
                # If L-Sign, also check for zooming (thumb-index distance changes)
                if gesture == "L_Sign":
                    if self.last_zoom_dist is None:
                        self.last_zoom_dist = thumb_index_dist
                    else:
                        dist_diff = thumb_index_dist - self.last_zoom_dist
                        # Zoom threshold
                        if abs(dist_diff) > 0.05 and current_time - self.last_zoom_time > 0.5:
                            if dist_diff > 0:
                                zoom_in()
                            else:
                                zoom_out()
                            self.last_zoom_time = current_time
                            self.last_zoom_dist = thumb_index_dist
                            current_gesture_str = "Zooming"
                
        # Release Pinch
        if not is_pinching_index and self.is_pinching:
            self.is_pinching = False
            if self.drag_started:
                self.mouse.release()
                self.drag_started = False
                logger.info("Released Drag")

        # Right Click
        if gesture == "Pinch_Middle":
            current_gesture_str = "Right Click"
            self.mouse.right_click()

        # Scroll & Chrome Open (Two Fingers)
        if gesture == "Two_Fingers_Up":
            if self.two_finger_start_time == 0:
                self.two_finger_start_time = current_time
                self.scroll.prev_y = cam_y
                
            # Detect movement vs static
            diff_y = cam_y - self.scroll.prev_y if self.scroll.prev_y else 0
            
            if abs(diff_y) > Config.SCROLL_DEADZONE * 1000: # Pixel diff
                current_gesture_str = "Scroll"
                self.scroll.scroll(cam_y)
                self.two_finger_start_time = current_time # Reset timer while moving
            else:
                # If static for 1 second, open Chrome
                if current_time - self.two_finger_start_time > 1.0:
                    current_gesture_str = "Open Chrome"
                    if current_time - self.launcher.last_launch_time > 2.0:
                        self.launcher.launch("Google Chrome")
                        self.launcher.last_launch_time = current_time

        # Volume (Three Fingers Vertical Move)
        elif gesture == "Three_Fingers_Up":
            current_gesture_str = "Volume Control"
            vol_level = self.volume.scroll_volume(cam_y)

        # App Switcher (Four Fingers Horizontal Move)
        elif gesture == "Four_Fingers_Up":
            if self.app_switcher_x is None:
                self.app_switcher_x = cam_x
                
            diff_x = cam_x - self.app_switcher_x
            
            # Swipe Threshold (e.g. 100 pixels)
            if abs(diff_x) > 100:
                current_gesture_str = "App Switcher"
                if current_time - self.launcher.last_launch_time > 1.0:
                    trigger_app_switcher()
                    self.launcher.last_launch_time = current_time
                    self.app_switcher_x = cam_x # Reset to allow another swipe

        # Open Apps
        elif gesture == "Thumbs_Up":
            current_gesture_str = "WhatsApp"
            if current_time - self.launcher.last_launch_time > 2.0:
                self.launcher.launch("WhatsApp")
                self.launcher.last_launch_time = current_time
                
        elif gesture == "Pinky_Up":
            current_gesture_str = "Finder"
            if current_time - self.launcher.last_launch_time > 2.0:
                self.launcher.launch("Finder")
                self.launcher.last_launch_time = current_time
            
        return current_gesture_str, vol_level, brt_level, "Active"
