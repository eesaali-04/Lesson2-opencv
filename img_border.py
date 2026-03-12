import cv2
img = cv2.imread('tom.png', 1)
border_img = cv2.copyMakeBorder(img, 10,10,10,10, cv2.BORDER_CONSTANT, value = (1,150,200))
cv2.imshow('bordered image' , border_img)
cv2.waitKey(0)
cv2.destroyAllWindows()