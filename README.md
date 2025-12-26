# FiveM Minigame Automation Script

An automated Python script that detects and completes color-based minigames in FiveM by monitoring screen regions for blue and red color overlaps, then automatically triggering the appropriate actions.

## 🎯 What It Does

This script automates a specific FiveM minigame that requires:
1. **Detecting blue and red colors** on your screen in a specified region
2. **Waiting for overlap** between the blue and red areas
3. **Pressing 'E'** when the overlap is detected
4. **Automatically restarting** the minigame by clicking the center of the region

The script continuously monitors your screen and performs these actions automatically, allowing you to complete minigames without manual intervention.

## 📋 Requirements

- **Python 3.7+**
- **OpenCV** (`cv2`) - For image processing and color detection
- **NumPy** - For array operations
- **PyAutoGUI** - For screen capture and input automation

## 🔧 Installation

1. **Install Python dependencies:**
   ```bash
   pip install opencv-python numpy pyautogui
   ```

2. **Download the script:**
   - Save `FiveM_Mining.py` to your desired location

## 🚀 Usage

1. **Configure the script** (see Configuration section below)
2. **Start the minigame** in FiveM
3. **Run the script:**
   ```bash
   python FiveM_Mining.py
   ```
4. **Monitor the console output** - The script will print detection values and success messages

### Console Output

The script provides real-time feedback:
- `blue_area=X, red_area=Y, overlap_area=Z` - Shows detection values
- `SUCCESS: overlap_area=X, pressed E.` - Confirms when action is triggered
- `Held left click at (X, Y) to start next minigame.` - Confirms restart action

## ⚙️ Configuration

**Important:** The default values are optimized for a specific setup. You **must** adjust these values for your screen resolution, monitor setup, and game settings.

### 1. Screen Region (Most Important!)

```python
screen_region = (860, 440, 200, 200)  # (x, y, width, height)
```

- Defines the screen area to monitor for the minigame
- **How to find your values:**
  - Use a screen capture tool or screenshot software
  - Note the X, Y coordinates of the top-left corner of the minigame area
  - Measure the width and height of the minigame area
  - Update the tuple with your values

### 2. Color Detection Ranges (HSV Format)

#### Blue Color Range
```python
blue_lower = np.array([100, 50, 0])   # [Hue, Saturation, Value]
blue_upper = np.array([140, 255, 255])
```

#### Red Color Range
```python
red_lower = np.array([0, 150, 150])
red_upper = np.array([10, 255, 255])
red_lower2 = np.array([160, 150, 150])  # Red wraps around in HSV
red_upper2 = np.array([180, 255, 255])
```

**Adjustment Guide:**
- **Hue (first value):** The color itself
  - For blue: Lower if too dark/purple, raise if too cyan/light
  - For red: Adjust between 0-10 and 160-180 ranges
- **Saturation (second value):** Color intensity
  - Lower if colors appear washed out
  - Higher if colors are too vibrant
- **Value (third value):** Brightness
  - Lower if colors are too dark
  - Higher if colors are too bright

**Tip:** Use a color picker tool to get exact HSV values from your screen.

### 3. Detection Sensitivity

```python
overlap_threshold = 10   # Minimum overlap area to trigger action
min_red_area = 5         # Minimum red area to consider valid
red_dilate_kernel = np.ones((4, 4), np.uint8)  # Red expansion kernel
```

**Troubleshooting:**
- **Too many false triggers?**
  - Increase `overlap_threshold` (try 15-20)
  - Increase `min_red_area` (try 8-10)
  - Decrease `red_dilate_kernel` size (try (3,3))

- **Missing detections?**
  - Decrease `overlap_threshold` (try 5-8)
  - Decrease `min_red_area` (try 3-5)
  - Increase `red_dilate_kernel` size (try (5,5) or (6,6))

### 4. Timing Settings

```python
detection_cooldown = 0.2  # Seconds between detections
restart_delay = 1.0       # Seconds to wait after pressing 'E'
```

**Adjust if:**
- Multiple triggers per minigame → Increase `detection_cooldown`
- Missing rapid minigames → Decrease `detection_cooldown`
- Game takes longer to restart → Increase `restart_delay`
- Game restarts quickly → Decrease `restart_delay`

## 🔍 How It Works

1. **Screen Capture:** Continuously captures a specified region of your screen
2. **Color Detection:** Converts the image to HSV color space and detects blue and red pixels
3. **Overlap Detection:** Checks if blue and red areas overlap (with red area slightly expanded for tolerance)
4. **Action Trigger:** When overlap exceeds the threshold, presses 'E' key
5. **Auto-Restart:** Clicks the center of the region to start the next minigame
6. **Cooldown:** Prevents multiple triggers during the same minigame

## 🐛 Troubleshooting

### Blue area is always 0
- **Problem:** Blue color not being detected
- **Solution:** 
  - Check `screen_region` coordinates
  - Adjust `blue_lower` and `blue_upper` HSV values
  - Verify the minigame is visible in the specified region

### Red area is too small
- **Problem:** Red color detection is too strict
- **Solution:**
  - Adjust `red_lower`, `red_upper`, `red_lower2`, `red_upper2` HSV values
  - Decrease `min_red_area` threshold
  - Increase `red_dilate_kernel` size

### Overlap area is always too low
- **Problem:** Blue and red aren't overlapping enough
- **Solution:**
  - Decrease `overlap_threshold`
  - Increase `red_dilate_kernel` size to make red detection more forgiving
  - Check that both colors are being detected correctly

### False positives (triggering when it shouldn't)
- **Problem:** Script triggers too easily
- **Solution:**
  - Increase `overlap_threshold`
  - Increase `min_red_area`
  - Decrease `red_dilate_kernel` size

### Missing detections
- **Problem:** Script doesn't trigger when it should
- **Solution:**
  - Decrease `overlap_threshold`
  - Decrease `min_red_area`
  - Increase `red_dilate_kernel` size
  - Verify color detection ranges are correct

## 📝 Notes

- The script runs in an infinite loop - press `Ctrl+C` to stop
- Make sure the minigame window is visible and not minimized
- Screen resolution and display scaling may affect coordinates
- Different monitors, graphics settings, or game configurations may require different values
- Test and adjust values while watching the console output for best results

## ⚠️ Disclaimer

This script is for educational purposes. Use at your own risk. Make sure automation is allowed on the server you're playing on.

## 📄 License

This project is provided as-is for personal use.

