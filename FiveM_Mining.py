import cv2
import numpy as np
import pyautogui
import time


# ============================================================================
# CONFIGURATION - ADJUST THESE VALUES FOR YOUR SETUP
# ============================================================================

# Screen region to capture: (x, y, width, height)
# Use a screen capture tool to find the exact coordinates of the minigame area
# Default: (860, 440, 200, 200)
screen_region = (860, 440, 200, 200)

# Blue color detection range (HSV format)
# If blue is not detected well:
#   - Lower the first value (Hue) if blue appears too dark/purple
#   - Raise the first value if blue appears too cyan/light
#   - Adjust second value (Saturation) if blue is too washed out (lower) or too vibrant (higher)
#   - Adjust third value (Value/Brightness) if blue is too dark (lower) or too bright (higher)
blue_lower = np.array([100, 50, 0])   # [Hue, Saturation, Value]
blue_upper = np.array([140, 255, 255]) 

# Red color detection range (HSV format)
# Red wraps around in HSV, so we need two ranges
# If red is not detected well:
#   - Adjust the first value (Hue): 0-10 and 160-180 cover red
#   - Adjust second value (Saturation): lower if red is washed out, higher if too vibrant
#   - Adjust third value (Value): lower if red is too dark, higher if too bright
red_lower = np.array([0, 150, 150])   # First red range [Hue, Saturation, Value]
red_upper = np.array([10, 255, 255])  
red_lower2 = np.array([160, 150, 150]) # Second red range (wraps around)
red_upper2 = np.array([180, 255, 255])

# Detection sensitivity settings
overlap_threshold = 10   # Minimum overlap area between blue and red to trigger action
                         # INCREASE if getting false positives (too sensitive)
                         # DECREASE if missing detections (not sensitive enough)
                         # Try: 5-20 range

min_red_area = 5         # Minimum red area to consider valid
                         # INCREASE if detecting red noise/artifacts
                         # DECREASE if missing small red areas
                         # Try: 3-10 range

# Red mask dilation kernel size
# Makes red detection more forgiving by expanding the red area slightly
# INCREASE (e.g., (5,5) or (6,6)) if red detection is too strict
# DECREASE (e.g., (3,3) or (2,2)) if getting too many false overlaps
red_dilate_kernel = np.ones((4, 4), np.uint8)  # Try: (3,3) to (6,6)

# Timing settings
detection_cooldown = 0.2  # Seconds to wait before allowing another detection
                          # INCREASE if triggering multiple times per minigame
                          # DECREASE if missing rapid minigames
                          # Try: 0.1-0.5 range

restart_delay = 1.0       # Seconds to wait after pressing 'E' before clicking
                          # Adjust based on how long your game takes to restart
                          # Try: 0.5-2.0 range

# ============================================================================
# DEBUGGING TIPS:
# ============================================================================
# 1. Watch the console output - it shows blue_area, red_area, and overlap_area
# 2. If blue_area is 0, adjust screen_region or blue color ranges
# 3. If red_area is too small, adjust red color ranges or min_red_area
# 4. If overlap_area is too low, adjust overlap_threshold or red_dilate_kernel
# 5. Use a color picker tool to get exact HSV values from your screen
# ============================================================================

detected = False
last_detected_time = 0
last_debug_time = 0  


while True:
    
    screenshot = pyautogui.screenshot(region=screen_region)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    
    blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)
    blue_mask_area = cv2.countNonZero(blue_mask)

    
    if blue_mask_area == 0:
        detected = False
        continue

    
    red_mask1 = cv2.inRange(hsv, red_lower, red_upper)
    red_mask2 = cv2.inRange(hsv, red_lower2, red_upper2)
    red_mask = cv2.bitwise_or(red_mask1, red_mask2)
    red_mask_area = cv2.countNonZero(red_mask)

    
    red_mask_dilated = cv2.dilate(red_mask, red_dilate_kernel, iterations=1)

    
    overlap_mask = cv2.bitwise_and(blue_mask, red_mask_dilated)
    overlap_area = cv2.countNonZero(overlap_mask)

    
    now = time.time()
    if now - last_debug_time > 0.2:  
        print(f"blue_area={blue_mask_area}, red_area={red_mask_area}, overlap_area={overlap_area}")
        last_debug_time = now

    
    if overlap_area >= overlap_threshold and red_mask_area >= min_red_area and not detected:
        detected = True
        last_detected_time = time.time()
        pyautogui.press('e')  
        print(f"SUCCESS: overlap_area={overlap_area}, pressed E.")
        
        time.sleep(restart_delay)  
        center_x = screen_region[0] + screen_region[2] // 2
        center_y = screen_region[1] + screen_region[3] // 2
        pyautogui.mouseDown(center_x, center_y)  
        time.sleep(0.1)  
        pyautogui.mouseUp(center_x, center_y)    
        print(f"Held left click at ({center_x}, {center_y}) to start next minigame.")
    
    
    if detected and (time.time() - last_detected_time) > detection_cooldown:
        if overlap_area < 1:
            detected = False