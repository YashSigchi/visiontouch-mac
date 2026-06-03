import cv2
from config import Config
from utils.logger import logger

class Camera:
    def __init__(self):
        self.cap = cv2.VideoCapture(Config.CAMERA_INDEX)
        
        if not self.cap.isOpened():
            logger.error(f"Failed to open camera with index {Config.CAMERA_INDEX}")
            raise Exception("Camera not available. Please check permissions and connection.")
        
        # Try to set width and height
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, Config.CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, Config.CAMERA_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, Config.FPS_TARGET)
        
        logger.info("Camera initialized successfully.")

    def read_frame(self):
        """
        Reads a frame from the camera, flips it horizontally (mirror effect),
        and returns it.
        """
        success, frame = self.cap.read()
        if not success:
            logger.warning("Ignoring empty camera frame.")
            return None
        
        # Flip frame horizontally for a selfie-view display
        frame = cv2.flip(frame, 1)
        return frame

    def release(self):
        """
        Releases the camera resource.
        """
        self.cap.release()
