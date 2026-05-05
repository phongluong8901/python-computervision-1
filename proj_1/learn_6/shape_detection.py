#1. Convert the image into gray sacale
#2. find the edges in the image using Canny Edge Detector
#3. find and draw contours
#4. find the corner points

import cv2

#read an image using
image = cv2.imread("../Resources/Images/shapes.png")

#Copy of the image
imageCopy = image.copy()

#convert the image to gray scale
imageGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#find the edges in the image using Canny Edge Detector
imageCanny = cv2.Canny(imageGray, 50, 50)   #Thuật toán Canny giúp tìm ra các đường biên của các vật thể trong ảnh.

#find and draw contours
# cv2.RETR_EXTERNAL: Chỉ lấy các đường bao bên ngoài cùng của vật thể.
# cv2.CHAIN_APPROX_NONE: Lưu lại tất cả các điểm trên đường bao (không nén).
contours, hirearchy = cv2.findContours(imageCanny, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

for cnt in contours:
    area = cv2.contourArea(cnt)
    print("Area of the contour", area)

    if area > 1000:
        # Vẽ lại các đường bao đã tìm thấy lên bản sao của ảnh.
        # (255,0,0): Màu xanh lam (Blue).
        # 5: Độ dày của nét vẽ
        # -1: Vẽ toàn bộ các đoạn thẳng nối các điểm góc này.
        cv2.drawContours(imageCopy, cnt, -1, (255,0,0), 5)

        #calculate the curve length
        peri = cv2.arcLength(cnt, True)
        print(peri)

        #Corner Points
        approx = cv2.approxPolyDP(cnt, 0.02*peri, True) #Nếu con số này càng nhỏ, đường xấp xỉ càng bám sát đường bao gốc (nhiều điểm)
        print(approx)
        print("Length of the corner points: ", len(approx))

        #draw points corner
        cv2.drawContours(imageCopy, approx, -1, (0,0,255), 8)

        #creating bouding boxes arounds each shape
        x,y,w,h = cv2.boundingRect(approx)
        cv2.rectangle(imageCopy, (x,y), (x+w, y+h), (255,0,0), 2)

        if len(approx) == 3:
            objtype = "Triangle"
        elif len(approx) > 4:
            objtype = "Circle"
        elif len(approx) == 4:
            aspRatio = w/h
            if aspRatio > 0.98 and aspRatio < 1.03:
                objtype = "Square"
            else:
                objtype = "Rectangle"
        else:
            objtype = "None"
        
        cv2.putText(imageCopy, objtype, (x + (w//2), y + (h//2)), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0,0,0), 1)

#display the image
cv2.imshow("image", image)
cv2.imshow("imageCanny", imageCanny)
cv2.imshow("imageCopy", imageCopy)

cv2.waitKey(0)
cv2.destroyAllWindows()

