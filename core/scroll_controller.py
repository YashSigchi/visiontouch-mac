import pyautogui
from config import Config
from utils.logger import logger

class ScrollController:
    def __init__(self):
        self.prev_y = None

    def scroll(self, current_y):
        """
        Scrolls based on the vertical movement of the hand.
        current_y is typically the y-coordinate of the index finger or center of hand.
        """
        if self.prev_y is None:
            self.prev_y = current_y
            return

        diff_y = current_y - self.prev_y
        
        # Deadzone to prevent jittery scrolling
        if abs(diff_y) > Config.SCROLL_DEADZONE:
            # Positive diff_y means hand moved down -> scroll down (negative scroll value usually)
            # MacOS scroll direction might be "Natural", so we tune the sign if needed.
            # Usually, PyAutoGUI scroll positive is up, negative is down.
            scroll_amount = int(-diff_y * Config.SCROLL_SENSITIVITY) 
            
            try:
                pyautogui.scroll(scroll_amount)
                # logger.debug(f"Scrolled {scroll_amount}")
            except Exception as e:
                logger.error(f"Scroll error: {e}")

        self.prev_y = current_y

    def reset(self):
        """
        Resets the previous y coordinate so that the next scroll starts fresh.
        """
        self.prev_y = None
