import cv2

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#Crop image
imageCropped = image[332:664, 500:1000]


#display the image
cv2.imshow("image", image)
cv2.imshow("imaeg Cropped", imageCropped)

cv2.waitKey(0)

cv2.destroyAllWindows()
