#1. Convert the image to gray scale
#2. find the edges in the image using Canny Edge Detector
#3. find and draw the contours
#4. find the corner points
#5. apply warap perspective

# Thấp (ví dụ: 50, 100)	Lấy được nhiều chi tiết, nhưng dễ bị dính nhiễu (nhiều chấm trắng li ti).
# Cao (ví dụ: 200, 250)	Ảnh sạch, chỉ lấy các khung hình chính, nhưng dễ mất nét.

import cv2
import numpy as np

# Đọc hình ảnh từ đường dẫn
image = cv2.imread("../Resources/Images/documentscanner.jpg")
print("Image shape: ", image.shape) # In ra kích thước ảnh gốc (H, W, C)

# Resize ảnh về kích thước cố định để dễ xử lý và hiển thị
image = cv2.resize(image, (768, 800))
print("Image shape: ", image.shape)

# Tạo bản sao để vẽ các đường contour lên đó mà không hỏng ảnh gốc
imageCopy = image.copy()

# Định nghĩa kích thước mục tiêu cho ảnh sau khi "trải phẳng" (Warp)
width = 768
height = 800

def preprocessing(image):
    # 1. Convert the image to gray scale: Chuyển sang ảnh xám để giảm độ phức tạp màu sắc
    imageGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. find the edges in the image using Canny Edge Detector: Phát hiện các đường biên
    # Ngưỡng 200, 200 lọc rất mạnh, chỉ lấy các cạnh cực kỳ rõ nét
    imageCanny = cv2.Canny(imageGray, 200, 200)

    return imageCanny

def findDrawContours(imageCanny):
    maxarea = 0         # Biến lưu diện tích lớn nhất tìm được
    biggets = np.array([]) # Mảng lưu tọa độ 4 góc của hình lớn nhất
    
    # 3. find and draw the contours: Tìm tất cả các đường bao trong ảnh Canny
    contours, hireachy = cv2.findContours(imageCanny, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    
    # Duyệt qua từng đường bao để tìm tờ giấy (hình chữ nhật có diện tích lớn nhất)
    for cnt in contours:
        area = cv2.contourArea(cnt) # Tính diện tích của đường bao hiện tại

        if area > 1000: # Chỉ xử lý nếu vật thể đủ lớn (lọc nhiễu)
            # Vẽ đường bao màu xanh lam lên ảnh copy
            cv2.drawContours(imageCopy, cnt, -1, (255,0,0), 2)

            # calculate the curve length: Tính chu vi đường bao
            peri = cv2.arcLength(cnt, True)
            
            # 4. find the corner points: Xấp xỉ đường bao thành đa giác để tìm các điểm góc
            apporx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
            print(len(apporx)) # In số lượng góc (nếu là 4 thì khả năng cao là tờ giấy)

            # Kiểm tra nếu là hình tứ giác và có diện tích lớn nhất từ trước đến nay
            if area > maxarea and len(apporx) == 4:
                biggets = apporx
                maxarea = area

    # Vẽ các điểm góc tìm được của vật thể cuối cùng lên ảnh
    cv2.drawContours(imageCopy, apporx, -1, (255, 255, 0), 10)
    
    return biggets, imageCopy

def reorder(biggets):
    # Định dạng lại mảng từ (4,1,2) về (4,2) để dễ tính toán
    biggets = biggets.reshape((4,2))
    biggetsNew = np.zeros((4,1,2), np.int32) # Mảng mới để lưu 4 góc theo đúng thứ tự
    
    # Tính tổng (x+y): Góc trái-trên có tổng nhỏ nhất, phải-dưới có tổng lớn nhất
    add = biggets.sum(1)
    biggetsNew[0] = biggets[np.argmin(add)] # Top-Left
    biggetsNew[3] = biggets[np.argmax(add)] # Bottom-Right
    
    # Tính hiệu (y-x): Góc phải-trên có hiệu nhỏ nhất, trái-dưới có hiệu lớn nhất
    diff = np.diff(biggets, axis = 1)
    biggetsNew[1] = biggets[np.argmin(diff)] # Top-Right
    biggetsNew[2] = biggets[np.argmax(diff)] # Bottom-Left

    return biggetsNew

def getWarp(image, biggets):
    # 5. apply warap perspective: Kỹ thuật trải phẳng hình ảnh
    pts1 = np.float32(biggets) # Tọa độ 4 góc hiện tại trên ảnh bị nghiêng
    # Tọa độ 4 góc tương ứng trên khung hình mới (phẳng)
    pts2 = np.float32([[0,0], [width,0], [0,height], [width, height]])
    
    # Tạo ma trận chuyển đổi dựa trên 2 tập hợp điểm
    matrix = cv2.getPerspectiveTransform(pts1, pts2)
    # Thực hiện biến đổi phối cảnh
    imageOutput = cv2.warpPerspective(image, matrix, (width, height))
    
    # Cắt bớt rìa ảnh (20 pixel mỗi cạnh) để loại bỏ các viền đen sau khi warp
    imageCropped = imageOutput[20: imageOutput.shape[0] - 20, 20: imageOutput.shape[1] - 20]

    return imageCropped

# --- BẮT ĐẦU CHƯƠNG TRÌNH ---
# Bước 1: Tiền xử lý ảnh để lấy các cạnh
imageCanny = preprocessing(image)

# Bước 2: Tìm đường bao và lấy tọa độ 4 góc của tờ giấy
biggets, imageDrawContours = findDrawContours(imageCanny)
print("Corner Points: ", biggets)

# Nếu tìm thấy tờ giấy (mảng biggets không rỗng)
if biggets.size != 0:
    # Sắp xếp lại thứ tự điểm góc để tránh ảnh bị ngược/xoắn khi warp
    biggetsNew = reorder(biggets)

    # Bước 3: Trải phẳng ảnh
    imageOutput = getWarp(image, biggetsNew)

    # Hiển thị các bước kết quả
    cv2.imshow("image", image)                    # Ảnh gốc
    cv2.imshow("imageDrawContours", imageDrawContours) # Ảnh đã tìm thấy tờ giấy
    cv2.imshow("imageOutput", imageOutput)        # Ảnh kết quả đã scan phẳng

else:
    # Nếu không tìm thấy, chỉ hiện ảnh gốc
    cv2.imshow("image", image)

cv2.waitKey(0) # Đợi nhấn phím để thoát
cv2.destroyAllWindows()