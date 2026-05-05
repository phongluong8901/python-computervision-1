import cv2

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#convert the image to gray scale
imageGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#display the image
cv2.imshow("image", image)
cv2.imshow("Gray scale tmage", imageGray)

cv2.waitKey(0)

cv2.destroyAllWindows()
