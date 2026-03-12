import cv2

# Read original image
image = cv2.imread('tom.png')
cv2.imshow('Original Image', image)
cv2.waitKey(0)

# Gaussian blur
gaussian_img = cv2.GaussianBlur(image,(7,7),0)
cv2.imshow('Gaussian image', gaussian_img)
cv2.waitKey(0)

# Median blur
median_img = cv2.medianBlur(image,5)
cv2.imshow('Median image',median_img)
cv2.waitKey(0)

# Bilateral blur
bilateral_img = cv2.bilateralFilter(image,9,75,75)
cv2.imshow('Bilateral image',bilateral_img)
cv2.waitKey(0)
cv2.destroyAllWindows()