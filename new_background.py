import numpy as np
import cv2 as cv
img = cv.imread("InputImage.jpg")
background = cv.imread("Background.jpg")
size=img.shape
new_background=cv.resize(background, (size[1], size[0]))
hsv_img = cv.cvtColor(img, cv.COLOR_BGR2HSV)
h, s, v = cv.split(hsv_img)
counts_h = [0] * 180
for row in h:
     for value in row:
         counts_h[value] += 1
max_count_h=0
max_index_h=0
for i in range(180):
     if counts_h[i] > max_count_h:
         max_count_h = counts_h[i]
         max_index_h = i
counts_s = [0] * 256
for row in s:
     for value in row:
         counts_s[value] += 1
max_count_s=0
max_index_s=0
for i in range(256):
     if counts_s[i] > max_count_s:
         max_count_s = counts_s[i]
         max_index_s = i    
result = img.copy()
H_threshold = 10
S_threshold = 20
for i in range(size[0]):
    for j in range(size[1]):
        it_is_background = (
            abs(h[i, j] - max_index_h) < H_threshold and
            abs(s[i, j] - max_index_s) < S_threshold)

        if it_is_background:
            result[i, j] = new_background[i, j]

cv.imshow("img",img)
cv.imshow("result", result)

cv.waitKey(0)
cv.destroyAllWindows()