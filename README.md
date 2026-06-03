# VisionTouch Mac

A production-quality Python project for macOS that transforms your webcam into a virtual touchscreen and gesture control system.

## Features & Controls Map

This project tracks your hands in 3D using the MediaPipe Tasks API and filters noise using a VR-grade **1€ Filter** for buttery smooth performance.

| Gesture | Finger/Hand Action | macOS Action |
| --- | --- | --- |
| **Cursor Move** | Move only index finger | Move mouse cursor |
| **Left Click** | Touch thumb + index finger | Left click |
| **Drag & Drop** | Hold thumb + index pinch | Drag and drop |
| **Right Click** | Touch thumb + middle finger | Right click |
| **Double Click** | Quickly pinch thumb + index twice | Double click |
| **Scroll Up/Down** | Index + middle finger up, move hand upward/downward | Scroll vertically |
| **Volume Control** | Three fingers up/down movement | Increase/decrease system volume |
| **Open WhatsApp**| Thumbs up gesture | Open WhatsApp |
| **Open Chrome** | Peace sign (index + middle finger) | Open Google Chrome |
| **Open Finder** | Only pinky finger up | Open Finder |
| **App Switcher** | Four-finger swipe left/right | Switch between apps (`Cmd + Tab`) |
| **Screenshot** | Clap gesture using both hands | Take screenshot |

## Prerequisites & Installation

### 1. Requirements
Ensure you are using macOS and Python 3.11+.

### 2. Setup Virtual Environment
It is highly recommended to use a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. System Permissions
When you run the app for the first time, macOS will ask for:
- **Camera Access**: Required to see your hand.
- **Accessibility Access**: Required to move the mouse cursor and simulate keystrokes (System Settings -> Privacy & Security -> Accessibility -> Terminal / IDE).
- **Automation Access**: Required for AppleScript commands (Volume control, Mission Control).

## Running the App
```bash
python main.py
```

## Troubleshooting
- **Cursor isn't moving**: Ensure your Terminal/IDE has Accessibility permissions in macOS Settings.
- **"AppleEvent timed out"**: Ensure Automation permissions are granted.
- **Jittery Cursor**: Ensure your hand is well-lit. The `1€ Filter` is tuned in `core/smoothing.py`, you can increase `min_cutoff` for even smoother (but slightly slower) tracking.
- **Clapping isn't registering**: Bring your hands together rapidly directly in front of the camera. The system triggers just before your palms touch.
