import cv2
import numpy as np
import time

def main():
    # Initialize webcam (0 is default built-in camera)
    cap = cv2.VideoCapture(0)
    
    # Allow camera to warm up and auto-adjust white balance
    print("Initializing camera... Stand out of the frame!")
    time.sleep(3)
    
    # Capture background frame (average multiple frames for stability)
    background = 0
    for i in range(30):
        ret, background = cap.read()
    
    # Flip background horizontally to match mirrored video display
    background = cv2.flip(background, 1)
    
    print("Background captured successfully. Put on your red cloak!")
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        # Flip current frame horizontally for intuitive interaction
        frame = cv2.flip(frame, 1)
        
        # Convert frame from BGR color space to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Define HSV range for Red Color (Red wraps around 0/180 in HSV)
        # Range 1: Lower red bounds
        lower_red1 = np.array([0, 120, 70])
        upper_red1 = np.array([10, 255, 255])
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        
        # Range 2: Upper red bounds
        lower_red2 = np.array([170, 120, 70])
        upper_red2 = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        
        # Combine both red masks
        mask = mask1 + mask2
        
        # Morphological operations to remove noise and refine edges
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations=2)
        mask = cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1)
        
        # Invert mask to get region without red cloak
        mask_inv = cv2.bitwise_not(mask)
        
        # Segment out the non-cloak regions from current frame
        res1 = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Segment out the cloak regions replaced by background
        res2 = cv2.bitwise_and(background, background, mask=mask)
        
        # Combine both outputs to produce final output
        final_output = cv2.addWeighted(res1, 1, res2, 1, 0)
        
        # Display the result
        cv2.imshow("Invisible Cloak", final_output)
        
        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()