import cv2
import mediapipe as mp
import time

# Khởi tạo đối tượng quay video từ webcam (ID là 0)
cap = cv2.VideoCapture(0)

# Khởi tạo thư viện MediaPipe Hands
mpHands = mp.solutions.hands
# Cấu hình mô hình nhận diện tay
hands = mpHands.Hands()

# Công cụ hỗ trợ vẽ các điểm landmark lên ảnh
mpDraw = mp.solutions.drawing_utils

pTime = 0 # Thời gian khung hình trước (Previous Time)
cTime = 0 # Thời gian khung hình hiện tại (Current Time)

while True:
    ret, frame = cap.read() # Đọc một khung hình từ webcam
    if ret:
        # 1. Chuyển hệ màu từ BGR (OpenCV) sang RGB (MediaPipe)
        frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # 2. Xử lý khung hình để tìm các bàn tay
        results = hands.process(frameRGB)
        
        # Nếu tìm thấy ít nhất một bàn tay
        if results.multi_hand_landmarks:
            # Duyệt qua từng bàn tay tìm được và phân loại (Trái/Phải)
            for handType, handLMS in zip(results.multi_handedness, results.multi_hand_landmarks):
                # Duyệt qua từng điểm khớp (landmark) trong 21 điểm của bàn tay
                for id, lm in enumerate(handLMS.landmark):
                    h, w, c = frame.shape # Lấy chiều cao, rộng và số kênh màu của ảnh
                    # Chuyển đổi tọa độ tỉ lệ (0-1) sang tọa độ pixel thực tế
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    
                    # In ra ID của điểm và tọa độ pixel (để debug)
                    # print(id, cx, cy)
                    
                    # Vẽ một hình tròn nhỏ tại mỗi khớp tay
                    # SỬA LỖI: Cú pháp đúng là cv2.circle(ảnh, (x, y), bán kính, màu, độ dày)
                    cv2.circle(frame, (cx, cy), 10, (255, 0, 255), cv2.FILLED)

                # Vẽ các đường nối giữa các điểm khớp (HAND_CONNECTIONS)
                mpDraw.draw_landmarks(frame, handLMS, mpHands.HAND_CONNECTIONS)

                # Xác định nhãn tay (Lưu ý: Camera thường bị ngược nên logic này cần kiểm tra thực tế)
                label = handType.classification[0].label 
                cv2.putText(frame, label, (cx, cy - 20), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

        # 3. Tính toán và hiển thị FPS (Số khung hình trên giây)
        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime
        # Vẽ giá trị FPS lên góc màn hình
        cv2.putText(frame, f'FPS: {int(fps)}', (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

        # Hiển thị kết quả ra cửa sổ
        cv2.imshow("Frame", frame)
        
        # Nhấn phím '1' để thoát vòng lặp
        if cv2.waitKey(1) & 0xFF == ord('1'):
            break
    else:
        break

# Giải phóng bộ nhớ
cap.release()
cv2.destroyAllWindows()