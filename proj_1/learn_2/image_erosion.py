import cv2
import numpy as np

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#detect edges inthe image using Canny Edge Detector
imageCanny = cv2.Canny(image, 100, 100)

#Dialation
kernel = np.ones((5,5), np.uint8)
imageDialation = cv2.dilate(imageCanny, kernel, iterations=1)

#Erosion: decrese 
imageErosion = cv2.erode(imageDialation, kernel, iterations=1)


#display the image
cv2.imshow("image", image)
cv2.imshow("Canny Edge Detector", imageCanny)
cv2.imshow("Image Dialation", imageDialation)
cv2.imshow("Image Erosion", imageErosion)



cv2.waitKey(0)

cv2.destroyAllWindows()
