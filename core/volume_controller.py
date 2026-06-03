from utils.macos_utils import set_system_volume
from config import Config

class VolumeController:
    def __init__(self):
        self.current_volume = 50
        self.prev_y = None

    def reset(self):
        self.prev_y = None

    def scroll_volume(self, current_y):
        """
        Adjusts volume based on the vertical movement of the hand.
        """
        if self.prev_y is None:
            self.prev_y = current_y
            return self.current_volume

        diff_y = current_y - self.prev_y
        
        # Deadzone (scaled for pixels)
        if abs(diff_y) > Config.SCROLL_DEADZONE * 1000:
            # Moving hand UP means smaller Y coordinate -> diff_y is negative.
            # Up should INCREASE volume -> subtract diff_y.
            vol_change = -diff_y * (Config.SCROLL_SENSITIVITY / 20.0)
            
            self.current_volume = max(0, min(100, self.current_volume + vol_change))
            
            set_system_volume(self.current_volume)
            self.prev_y = current_y

        return self.current_volume
