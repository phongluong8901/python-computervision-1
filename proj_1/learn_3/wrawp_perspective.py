import cv2
import numpy as np

# 1. Đọc ảnh
image = cv2.imread("../Resources/Images/card2.jpg")

if image is None:
    print("Không tìm thấy ảnh! Vui lòng kiểm tra lại đường dẫn.")
else:
    width, height = 250, 350

    # 4 điểm gốc trên ảnh (Tọa độ: [x, y])
    # Lưu ý: Thứ tự các điểm phải khớp nhau giữa pts1 và pts2
    # pts1 = np.float32([[112, 223], [280, 192], [158, 475], [348, 435]])
    pts1 = np.float32([[700, 156], [1122, 423], [290, 692], [727, 992]])

    # 4 điểm đích (Tương ứng: Trên-Trái, Trên-Phải, Dưới-Trái, Dưới-Phải)
    pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])

    # Tạo ma trận biến đổi (Không truyền 'image' vào đây)
    matrix = cv2.getPerspectiveTransform(pts1, pts2)

    # Thực hiện biến đổi (Dùng tuple (width, height))
    imageOutput = cv2.warpPerspective(image, matrix, (width, height))

    # Hiển thị
    cv2.imshow("Original Image", image)
    cv2.imshow("Warp Perspective Output", imageOutput)

    cv2.waitKey(0)
    cv2.destroyAllWindows()