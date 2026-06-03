import pyautogui
import time
from config import Config
from utils.math_utils import map_range
from core.smoothing import CursorSmoother
from utils.logger import logger

class MouseController:
    def __init__(self):
        self.smoother = CursorSmoother()
        self.last_click_time = 0
        self.is_dragging = False

    def get_screen_coordinates(self, cam_x, cam_y):
        """
        Maps camera coordinates to screen coordinates, taking into account the active frame margin.
        """
        # Map x and y within the active frame to the full screen
        screen_x = map_range(
            cam_x, 
            Config.FRAME_MARGIN_X, Config.CAMERA_WIDTH - Config.FRAME_MARGIN_X, 
            0, Config.SCREEN_WIDTH
        )
        screen_y = map_range(
            cam_y, 
            Config.FRAME_MARGIN_Y, Config.CAMERA_HEIGHT - Config.FRAME_MARGIN_Y, 
            0, Config.SCREEN_HEIGHT
        )
        
        # Clamp to screen boundaries
        screen_x = max(0, min(Config.SCREEN_WIDTH, screen_x))
        screen_y = max(0, min(Config.SCREEN_HEIGHT, screen_y))
        
        return screen_x, screen_y

    def move(self, cam_x, cam_y):
        """
        Moves the cursor to the mapped coordinates smoothly.
        """
        screen_x, screen_y = self.get_screen_coordinates(cam_x, cam_y)
        smooth_x, smooth_y = self.smoother.smooth(screen_x, screen_y)
        
        try:
            pyautogui.moveTo(smooth_x, smooth_y)
        except Exception as e:
            logger.error(f"Move error: {e}")

    def left_click(self):
        """
        Performs a left click if cooldown has passed.
        """
        current_time = time.time()
        if current_time - self.last_click_time > Config.CLICK_COOLDOWN:
            pyautogui.click()
            self.last_click_time = current_time
            logger.info("Left Click")

    def right_click(self):
        """
        Performs a right click if cooldown has passed.
        """
        current_time = time.time()
        if current_time - self.last_click_time > Config.CLICK_COOLDOWN:
            pyautogui.click(button='right')
            self.last_click_time = current_time
            logger.info("Right Click")

    def double_click(self):
        """
        Performs a double click.
        """
        current_time = time.time()
        if current_time - self.last_click_time > Config.CLICK_COOLDOWN:
            pyautogui.doubleClick()
            self.last_click_time = current_time
            logger.info("Double Click")

    def drag(self, cam_x, cam_y):
        """
        Initiates or continues a drag operation.
        """
        screen_x, screen_y = self.get_screen_coordinates(cam_x, cam_y)
        smooth_x, smooth_y = self.smoother.smooth(screen_x, screen_y)
        
        if not self.is_dragging:
            pyautogui.mouseDown(button='left')
            self.is_dragging = True
            logger.info("Started Drag")
        
        try:
            pyautogui.moveTo(smooth_x, smooth_y)
        except Exception as e:
            pass

    def release(self):
        """
        Releases the mouse button if dragging.
        """
        if self.is_dragging:
            pyautogui.mouseUp(button='left')
            self.is_dragging = False
            logger.info("Released Drag")
