import cv2
import numpy as np

img = cv2.imread('tom.png', 1)

# Kernal is used for erosion as an input
kernal = np.ones((5,5), np.uint8)
image = cv2.erode(img,kernal)
cv2.imshow('eroded tom', image)
cv2.waitKey(0)
cv2.destroyAllWindows()