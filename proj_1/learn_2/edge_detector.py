import cv2

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#detect edges inthe image using Canny Edge Detector
imageCanny = cv2.Canny(image, 100, 100)
imageCanny2 = cv2.Canny(image, 150, 200)

#display the image
cv2.imshow("image", image)
cv2.imshow("Canny Edge Detector", imageCanny)
cv2.imshow("Canny 2 Edge Detector", imageCanny2)

cv2.waitKey(0)

cv2.destroyAllWindows()
