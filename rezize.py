import cv2

# Read image in original format
img = cv2.imread('jerry.png', 1)
cv2.imshow('Original jerry', img)
cv2.waitKey(0)

# Resize the image
resized_img = cv2.resize(img,(500,250))
cv2.imshow('Resized jerry', resized_img)
cv2.waitKey(0)
cv2.destroyAllWindows()