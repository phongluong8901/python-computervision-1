import cv2
import numpy as np

# image = np.zeros((512, 512))
# print(image.shape)

#To add color fuction we will give it 3 chanels
image = np.zeros((512, 512, 3), np.uint8)
print(image.shape)

# image[:] = 255,0,0  #mau blue toan bo
image[256:512, 0:512] = 255,0,0  #mau blue 1 phan
print(image.shape)

#Line
cv2.line(image, (0, 300), (300, 300), (0,255,0), 3)

#Rectangle
cv2.rectangle(image, (0,0), (300,250), (0,0,250), 3) #to vien do
# cv2.rectangle(image, (0,0), (300,250), (0,0,250), -1) #to toan bo do

#circle
cv2.circle(image, (250, 250), 40, (255,255,0), 5)
# cv2.circle(image, (250, 250), 40, (255,255,0), -1) #to toan bo  xanh

#Text on input
cv2.putText(image, "Opencv", (200, 200), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0,150,0),2)

#display the image
cv2.imshow("image", image)


cv2.waitKey(0)

cv2.destroyAllWindows()

