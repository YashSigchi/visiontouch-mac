import cv2
import time
from config import Config
from core.camera import Camera
from core.hand_tracker import HandTracker
from core.gesture_detector import GestureDetector
from core.gesture_actions import GestureActions
from utils.drawing_utils import draw_landmarks, draw_ui_overlay, draw_bounding_box
from utils.logger import logger

def main():
    logger.info("Starting VisionTouch Mac...")
    
    try:
        camera = Camera()
        hand_tracker = HandTracker()
        gesture_detector = GestureDetector()
        actions = GestureActions()
    except Exception as e:
        logger.error(f"Initialization failed: {e}")
        return

    pTime = 0
    
    logger.info("System Ready. Press 'q' in the window to quit.")

    while True:
        frame = camera.read_frame()
        if frame is None:
            continue

        h, w, c = frame.shape
        
        cv2.rectangle(frame, 
                      (Config.FRAME_MARGIN_X, Config.FRAME_MARGIN_Y), 
                      (w - Config.FRAME_MARGIN_X, h - Config.FRAME_MARGIN_Y), 
                      (255, 0, 255), 2)

        results = hand_tracker.process_frame(frame)
        
        current_gesture_str = "None"
        vol_level = None
        brt_level = None
        status = "Active"

        if results.hand_landmarks:
            primary_hand = results.hand_landmarks[0]
            gesture, aux_data = gesture_detector.detect_gesture(primary_hand)
            
            secondary_hand = None
            secondary_gesture = "None"
            secondary_aux_data = {}
            if len(results.hand_landmarks) > 1:
                secondary_hand = results.hand_landmarks[1]
                secondary_gesture, secondary_aux_data = gesture_detector.detect_gesture(secondary_hand)
            
            current_gesture_str, vol_level, brt_level, status = actions.process(
                gesture, aux_data, primary_hand, 
                secondary_gesture, secondary_aux_data, secondary_hand,
                w, h
            )
            
            for hand in results.hand_landmarks:
                draw_landmarks(frame, hand, hand_tracker.HAND_CONNECTIONS)
                bbox = hand_tracker.get_bounding_box(hand, w, h)
                draw_bounding_box(frame, bbox)

        cTime = time.time()
        fps = 1 / (cTime - pTime) if pTime != 0 else 0
        pTime = cTime

        draw_ui_overlay(frame, fps, current_gesture_str, vol_level, brt_level, status)

        cv2.imshow("VisionTouch Mac", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    logger.info("Shutting down...")
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
