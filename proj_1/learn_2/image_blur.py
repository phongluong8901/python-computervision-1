import cv2

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#convert the image to blur
imageBlur = cv2.GaussianBlur(image, (7,7), 0)

#display the image
cv2.imshow("image", image)
cv2.imshow("Blur scale tmage", imageBlur)

cv2.waitKey(0)

cv2.destroyAllWindows()
