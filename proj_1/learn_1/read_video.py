import cv2

#create a bideo capture object
cap = cv2.VideoCapture("../Resources/Videos/video5.mp4")

while True:
    ret, frame = cap.read()

    if ret:
        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('1'):
            break
    else:
        break

#Realase the video capture object
cap.release()
#close all the  frames
cv2.destroyAllWindows()