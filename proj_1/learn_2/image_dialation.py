import cv2
import numpy as np

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#detect edges inthe image using Canny Edge Detector
imageCanny = cv2.Canny(image, 100, 100)

#Dialation: to increase the thickness of our edges
kernel = np.ones((5,5), np.uint8)
print(kernel)

# thickness 1
imageDialation = cv2.dilate(imageCanny, kernel, iterations=1)

#thickness 2 > thickness 1 > normal
imageDialation2 = cv2.dilate(imageCanny, kernel, iterations=2)

#display the image
cv2.imshow("image", image)
cv2.imshow("Canny Edge Detector", imageCanny)
cv2.imshow("Dialaation Detector", imageDialation)
cv2.imshow("Dialaation 2 Detector", imageDialation)


cv2.waitKey(0)

cv2.destroyAllWindows()
