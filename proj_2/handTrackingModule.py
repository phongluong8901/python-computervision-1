import cv2
import mediapipe as mp



class handDetector():
    def __init__(self, mode=False, max_hands=2, model_complexity=1, 
                 min_det_conf=0.7, min_tracking_confidence=0.7):
        # Khởi tạo các tham số cho mô hình MediaPipe
        self.mode = mode
        self.max_hands = max_hands
        self.model_complexity = model_complexity
        self.min_det_conf = min_det_conf
        self.min_tracking_confidence = min_tracking_confidence
        
        self.mphands = mp.solutions.hands
        # SỬA LỖI: tham số đầu tiên là static_image_mode (tương ứng self.mode)
        self.hands = self.mphands.Hands(self.mode, 
                                        self.max_hands,
                                        self.model_complexity,
                                        self.min_det_conf,
                                        self.min_tracking_confidence)
        self.mpDraw = mp.solutions.drawing_utils
        self.tipsIds = [4, 8, 12, 16, 20] # ID của 5 đầu ngón tay

    def findHands(self, img, draw=True):
        # Chuyển ảnh sang RGB vì MediaPipe yêu cầu
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        
        if self.results.multi_hand_landmarks:
            for handLMS in self.results.multi_hand_landmarks:
                if draw:
                    # Vẽ các điểm nối giữa các khớp tay
                    self.mpDraw.draw_landmarks(img, handLMS, self.mphands.HAND_CONNECTIONS)
        return img
    
    def findPosition(self, img, draw=True):
        self.allHands = [] # Danh sách chứa tất cả các bàn tay tìm được
        if self.results.multi_hand_landmarks:
            # SỬA LỖI: multi_handedness (viết đúng chính tả)
            for handType, handLMS in zip(self.results.multi_handedness, self.results.multi_hand_landmarks):
                myHand = {}
                lmList = []
                # SỬA LỖI: handLMS.landmark (không có s)
                for id, lm in enumerate(handLMS.landmark):
                    h, w, c = img.shape
                    cx, cy, cz = int(lm.x * w), int(lm.y * h), int(lm.z * w)
                    lmList.append([id, cx, cy, cz])
                
                myHand['lmList'] = lmList
                # Logic xác định tay Trái/Phải (MediaPipe bị ngược nên ta đảo lại)
                if handType.classification[0].label == "Right":
                    myHand["type"] = "Left"
                else:
                    myHand["type"] = "Right"
                
                self.allHands.append(myHand)
                
                if draw:
                    # Vẽ vòng tròn tại đầu ngón trỏ để kiểm tra
                    cv2.circle(img, (lmList[8][1], lmList[8][2]), 10, (255, 0, 0), cv2.FILLED)
        
        return self.allHands, img

def main():
    cap = cv2.VideoCapture(0)
    detector = handDetector() # Khởi tạo đối tượng từ Class
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        # 1. Tìm bàn tay
        frame = detector.findHands(frame)
        # 2. Lấy danh sách vị trí các khớp
        allHands, frame = detector.findPosition(frame)
        
        if allHands:
            # Ví dụ: Lấy thông tin bàn tay đầu tiên tìm được
            hand1 = allHands[0]
            lmList = hand1["lmList"]
            handType = hand1["type"]
            
            # Vẽ một vòng tròn xanh tại đầu ngón cái (ID 4)
            # SỬA LỖI: Cú pháp cv2.circle trong main
            cv2.circle(frame, (lmList[4][1], lmList[4][2]), 15, (0, 255, 0), cv2.FILLED)
            # Hiển thị loại tay (Trái/Phải)
            cv2.putText(frame, handType, (lmList[0][1], lmList[0][2]-20), 
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            
            fingers = detector.fingersUp(hand1)
            print(fingers)
            print(f"H1 = {fingers.count(1)}", end = "")

        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('1'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()