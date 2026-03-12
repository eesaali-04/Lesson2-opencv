import cv2

img = cv2.imread('tom.png', 1)
reflectborder_img = cv2.copyMakeBorder(img, 250,250,250,250, cv2.BORDER_REFLECT, value=1)
cv2.imshow('reflective tom border', reflectborder_img)
cv2.waitKey(0)
cv2.destroyAllWindows()