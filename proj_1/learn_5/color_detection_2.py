import cv2
import numpy as np

# Đọc ảnh một lần duy nhất ở ngoài vòng lặp
image = cv2.imread("../Resources/Images/carImage.png")


# Convert the image from BGR to HSV color
imageHSV = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

#create a separate arary with minimum and maximum HSV
# lower = np.array([0,172,78])
# upper = np.array([255,100,255])

lower = np.array([0, 78, 108])
upper = np.array([172, 255, 255])

#mask
mask = cv2.inRange(imageHSV, lower, upper)

#output image
imageOutput = cv2.bitwise_and(image, image, mask = mask)

#mask image
cv2.imshow("Mask", mask)
cv2.imshow("Output", imageOutput)

cv2.waitKey(0)
cv2.destroyAllWindows()