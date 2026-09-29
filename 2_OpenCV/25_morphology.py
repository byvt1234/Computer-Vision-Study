import cv2

img = cv2.imread("./images/circuit.bmp", cv2.IMREAD_GRAYSCALE)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))

dilated = cv2.dilate(img, kernel, iterations=1)
eroded = cv2.erode(img, kernel, iterations=1)

opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
closed = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)

cv2.imshow("original", img)
cv2.imshow("opened", opened)
cv2.imshow("closed", closed)
cv2.waitKey(0)
cv2.destroyAllWindows()