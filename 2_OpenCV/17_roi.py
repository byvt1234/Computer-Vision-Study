"""
ROI(Region of Interest)
이미지 전체가 아닌 특정 관심 영역만 선택해서 처리
"""

import cv2

img = cv2.imread("./images/sun.jpg")

x = 180
y = 17
w = 125
h = 120

roi = img[y:y+h, x:x+w]
roi_copy = roi.copy()

new_x = x + w
new_y = y

img[new_y:new_y+h, new_x:new_x+w] = roi_copy

cv2.rectangle(
    img,
    (x, y),
    (new_x+w, y+h),
    (0, 255, 0),
    2 # 두께
)


cv2.imshow("result", img)
cv2.imshow("ROI", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()