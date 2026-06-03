from utils.math_utils import map_range
from utils.macos_utils import set_system_brightness
from config import Config

class BrightnessController:
    def __init__(self):
        self.current_brightness = 50

    def adjust_brightness(self, distance):
        """
        Adjusts brightness based on the distance between pinky and thumb.
        distance: float representing normalized distance.
        """
        # Map distance to brightness percentage 0-100
        brt = map_range(
            distance, 
            Config.MIN_BRIGHTNESS_DIST, Config.MAX_BRIGHTNESS_DIST, 
            0, 100
        )
        brt = max(0, min(100, brt))
        
        if abs(self.current_brightness - brt) > 2:
            self.current_brightness = brt
            set_system_brightness(brt)
            
        return self.current_brightness
