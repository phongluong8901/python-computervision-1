import cv2
import numpy as np

def empty(a):
    pass

# Đọc ảnh một lần duy nhất ở ngoài vòng lặp
path = "../Resources/Images/carImage.png"
image = cv2.imread(path)

cv2.namedWindow("Trackbars")
cv2.resizeWindow("Trackbars", 640, 240)

# Khởi tạo 6 trackbar chuẩn xác
cv2.createTrackbar("Hue Min", "Trackbars", 0, 179, empty)
cv2.createTrackbar("Hue Max", "Trackbars", 179, 179, empty)
cv2.createTrackbar("Sat Min", "Trackbars", 0, 255, empty)
cv2.createTrackbar("Sat Max", "Trackbars", 255, 255, empty)
cv2.createTrackbar("Val Min", "Trackbars", 0, 255, empty)
cv2.createTrackbar("Val Max", "Trackbars", 255, 255, empty)

while True:
    if image is None:
        print("Không tìm thấy ảnh!")
        break

    # Chuyển sang HSV
    imageHSV = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Lấy giá trị từ Trackbar
    h_min = cv2.getTrackbarPos("Hue Min", "Trackbars")
    h_max = cv2.getTrackbarPos("Hue Max", "Trackbars")
    s_min = cv2.getTrackbarPos("Sat Min", "Trackbars")
    s_max = cv2.getTrackbarPos("Sat Max", "Trackbars")
    v_min = cv2.getTrackbarPos("Val Min", "Trackbars")
    v_max = cv2.getTrackbarPos("Val Max", "Trackbars")
    print(h_min, h_max, s_min, s_max, v_min, v_max)

    # create separate numpy array with minimum and maximum
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    # crete a mask
    mask = cv2.inRange(imageHSV, lower, upper)
    
    # Tạo ảnh kết quả chỉ chứa màu đã lọc
    imageResult = cv2.bitwise_and(image, image, mask=mask)

    # Hiển thị
    cv2.imshow("Original", image)
    cv2.imshow("Mask", mask) # Ảnh đen trắng thể hiện vùng chọn
    cv2.imshow("Result", imageResult) # Ảnh đã lọc màu

    # Nhấn 'q' để thoát
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()