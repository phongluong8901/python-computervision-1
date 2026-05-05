import cv2

#read an image using
image = cv2.imread("../Resources/Images/image1.jpg")

#height 664, width 1000, channels 3
#image Resize
imageResize = cv2.resize(image, (500, 332))
print(imageResize.shape)

imageResize2 = cv2.resize(image, (1200, 800))
print(imageResize2.shape)

#display the image
cv2.imshow("image", image)
cv2.imshow("imaeg Resize", imageResize)
cv2.imshow("imaeg Resize 2", imageResize2)

cv2.waitKey(0)

cv2.destroyAllWindows()
