import subprocess
import pyautogui
from utils.logger import logger

def set_system_volume(volume_level):
    try:
        volume_level = max(0, min(100, int(volume_level)))
        script = f'set volume output volume {volume_level}'
        subprocess.run(['osascript', '-e', script], check=True)
    except Exception as e:
        logger.error(f"Failed to set volume: {e}")

def set_system_brightness(brightness_level):
    try:
        logger.info(f"Target Brightness Level: {brightness_level}% (Note: Needs 'brightness' CLI for actual hardware change)")
    except Exception as e:
        logger.error(f"Failed to set brightness: {e}")

def launch_application(app_name):
    try:
        subprocess.run(['open', '-a', app_name], check=True)
        logger.info(f"Launched application: {app_name}")
    except Exception as e:
        logger.error(f"Failed to launch {app_name}: {e}")

def take_screenshot():
    try:
        import datetime
        import os
        desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d_at_%H.%M.%S')
        filename = os.path.join(desktop_path, f'Screen_Shot_{timestamp}.png')
        
        subprocess.run(['screencapture', filename], check=True)
        logger.info(f"Screenshot saved to {filename}")
    except Exception as e:
        logger.error(f"Failed to take screenshot: {e}")

def open_mission_control():
    try:
        script = '''
        tell application "System Events"
            key code 126 using control down
        end tell
        '''
        subprocess.run(['osascript', '-e', script], check=True)
        logger.info("Opened Mission Control")
    except Exception as e:
        logger.error(f"Failed to open Mission Control: {e}")

def trigger_app_switcher():
    try:
        pyautogui.hotkey('command', 'tab')
        logger.info("Triggered App Switcher")
    except Exception as e:
        logger.error(f"Failed to trigger App Switcher: {e}")

def lock_screen():
    try:
        # Ctrl + Cmd + Q locks the screen on macOS
        script = '''
        tell application "System Events"
            keystroke "q" using {control down, command down}
        end tell
        '''
        subprocess.run(['osascript', '-e', script], check=True)
        logger.info("Locked Screen")
    except Exception as e:
        logger.error(f"Failed to lock screen: {e}")

def zoom_in():
    try:
        pyautogui.hotkey('command', '=') # '=' is the unshifted '+' key
        logger.info("Zoomed In")
    except Exception as e:
        logger.error(f"Failed to Zoom In: {e}")

def zoom_out():
    try:
        pyautogui.hotkey('command', '-')
        logger.info("Zoomed Out")
    except Exception as e:
        logger.error(f"Failed to Zoom Out: {e}")
