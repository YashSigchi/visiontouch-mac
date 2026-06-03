import math
from utils.math_utils import calculate_distance
from config import Config

class GestureDetector:
    """
    Detects gestures based on normalized hand landmarks from MediaPipe.
    """
    def __init__(self):
        # MediaPipe landmark indices
        self.WRIST = 0
        self.THUMB_CMC = 1
        self.THUMB_MCP = 2
        self.THUMB_IP = 3
        self.THUMB_TIP = 4
        self.INDEX_FINGER_MCP = 5
        self.INDEX_FINGER_PIP = 6
        self.INDEX_FINGER_DIP = 7
        self.INDEX_FINGER_TIP = 8
        self.MIDDLE_FINGER_MCP = 9
        self.MIDDLE_FINGER_PIP = 10
        self.MIDDLE_FINGER_DIP = 11
        self.MIDDLE_FINGER_TIP = 12
        self.RING_FINGER_MCP = 13
        self.RING_FINGER_PIP = 14
        self.RING_FINGER_DIP = 15
        self.RING_FINGER_TIP = 16
        self.PINKY_MCP = 17
        self.PINKY_PIP = 18
        self.PINKY_DIP = 19
        self.PINKY_TIP = 20

    def get_landmark_point(self, landmarks, idx):
        return (landmarks[idx].x, landmarks[idx].y)

    def fingers_up(self, landmarks):
        """
        Returns a list of 5 booleans indicating if each finger is up.
        [Thumb, Index, Middle, Ring, Pinky]
        """
        fingers = []
        
        # Robust Thumb Check: Compare distance of thumb tip to pinky MCP vs thumb MCP to pinky MCP
        pinky_mcp = self.get_landmark_point(landmarks, self.PINKY_MCP)
        thumb_tip = self.get_landmark_point(landmarks, self.THUMB_TIP)
        thumb_mcp = self.get_landmark_point(landmarks, self.THUMB_MCP)
        
        if calculate_distance(thumb_tip, pinky_mcp) > calculate_distance(thumb_mcp, pinky_mcp):
            fingers.append(True)
        else:
            fingers.append(False)

        # Other fingers: Tip y is less than PIP y (lower y is higher on screen)
        tips_ids = [self.INDEX_FINGER_TIP, self.MIDDLE_FINGER_TIP, self.RING_FINGER_TIP, self.PINKY_TIP]
        pips_ids = [self.INDEX_FINGER_PIP, self.MIDDLE_FINGER_PIP, self.RING_FINGER_PIP, self.PINKY_PIP]
        
        for tip_id, pip_id in zip(tips_ids, pips_ids):
            if landmarks[tip_id].y < landmarks[pip_id].y:
                fingers.append(True)
            else:
                fingers.append(False)
                
        return fingers

    def get_pinch_distance(self, landmarks, finger1_tip_idx, finger2_tip_idx):
        p1 = self.get_landmark_point(landmarks, finger1_tip_idx)
        p2 = self.get_landmark_point(landmarks, finger2_tip_idx)
        return calculate_distance(p1, p2)

    def detect_gesture(self, landmarks):
        """
        Returns a string representing the detected gesture and some auxiliary data.
        """
        fingers = self.fingers_up(landmarks)
        
        thumb_index_dist = self.get_pinch_distance(landmarks, self.THUMB_TIP, self.INDEX_FINGER_TIP)
        thumb_middle_dist = self.get_pinch_distance(landmarks, self.THUMB_TIP, self.MIDDLE_FINGER_TIP)
        thumb_pinky_dist = self.get_pinch_distance(landmarks, self.THUMB_TIP, self.PINKY_TIP)
        
        gesture = "None"
        aux_data = {}
        
        # Explicit pinches take priority over "Closed_Fist" to prevent pausing
        is_pinching_index = thumb_index_dist < Config.PINCH_THRESHOLD
        is_pinching_middle = thumb_middle_dist < Config.PINCH_THRESHOLD
        
        if is_pinching_index:
            gesture = "Pinch_Index"
        elif is_pinching_middle:
            gesture = "Pinch_Middle"
        elif fingers == [False, False, False, False, False]:
            gesture = "Closed_Fist"
        elif fingers == [True, True, True, True, True]:
            gesture = "Open_Palm"
        elif fingers == [True, False, False, False, False]:
            gesture = "Thumbs_Up"
        elif fingers == [True, True, False, False, False]:
            gesture = "L_Sign" # Used for Cursor and Zoom
        elif fingers == [False, True, False, False, False]:
            gesture = "Index_Up" # Used for Cursor
        elif fingers == [False, True, True, False, False]:
            gesture = "Two_Fingers_Up"
        elif fingers == [False, True, True, True, False]:
            gesture = "Three_Fingers_Up"
        elif fingers == [False, True, True, True, True]:
            gesture = "Four_Fingers_Up"
        elif fingers == [False, False, False, False, True]:
            gesture = "Pinky_Up"
        
        aux_data['thumb_index_dist'] = thumb_index_dist
        aux_data['thumb_middle_dist'] = thumb_middle_dist
        aux_data['thumb_pinky_dist'] = thumb_pinky_dist
        
        return gesture, aux_data
