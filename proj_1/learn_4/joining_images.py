import cv2
import numpy as np

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#gray
imageGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#We will stack the images with itself, first i will use the horizontal stack fuction
imageHor = np.hstack((image, image, image, image))

#Vertical stack
imageVer = np.vstack((imageGray, imageGray))

#display the image
cv2.imshow("image", image)
cv2.imshow("Horizontal Stack Image", imageHor)
cv2.imshow("Vertical Stack Image", imageVer)

cv2.waitKey(0)

cv2.destroyAllWindows()
