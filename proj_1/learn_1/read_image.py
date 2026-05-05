#import the required libraries
import cv2

#read image using opencv2
image = cv2.imread("../Resources/Images/image1.jpg")

#Display the image
cv2.imshow("Image", image)

cv2.waitKey(0)

cv2.destroyAllWindows()