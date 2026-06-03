from utils.macos_utils import launch_application
import time
from utils.logger import logger

class AppLauncher:
    def __init__(self):
        self.last_launch_time = 0
        self.cooldown = 2.0 # Seconds between allowed launches

    def launch(self, app_name):
        current_time = time.time()
        if current_time - self.last_launch_time > self.cooldown:
            logger.info(f"Triggering launch for: {app_name}")
            launch_application(app_name)
            self.last_launch_time = current_time
