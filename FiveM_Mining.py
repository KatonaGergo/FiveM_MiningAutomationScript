import cv2
import numpy as np
import pyautogui
import time



screen_region = (860, 440, 200, 200)
blue_lower = np.array([100, 50, 0])   
blue_upper = np.array([140, 255, 255]) 

red_lower = np.array([0, 150, 150])   
red_upper = np.array([10, 255, 255])  
red_lower2 = np.array([160, 150, 150]) 
red_upper2 = np.array([180, 255, 255])

detection_cooldown = 0.2  
restart_delay = 1.0       
overlap_threshold = 10  
min_red_area = 5  

detected = False
last_detected_time = 0
last_debug_time = 0  
red_dilate_kernel = np.ones((4, 4), np.uint8)  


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
