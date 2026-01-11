from ultralytics import YOLO
import cv2
import pyautogui

# Load YOUR trained model
model = YOLO("best.pt") 

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret: break

    # Run inference
    results = model(frame, conf=0.5, verbose=False) # conf=0.5 reduces false triggers
    
    # Visualize
    annotated_frame = results[0].plot()
    
    # Game Logic
    if results[0].boxes:
        # Get the top detected class
        cls_id = int(results[0].boxes.cls[0])
        class_name = model.names[cls_id]
        
        # MAPPING: Paper -> Jump, Rock -> Duck
        if class_name == "Paper": 
            pyautogui.press("space")
            cv2.putText(annotated_frame, "JUMP!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
            
        elif class_name == "Rock":
            pyautogui.press("down")
            cv2.putText(annotated_frame, "DUCK!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

    cv2.imshow("AI Controller", annotated_frame)
    if cv2.waitKey(1) == ord("q"): break

cap.release()
cv2.destroyAllWindows() 