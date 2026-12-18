"""B3. Sobel edge detection"""

import cv2
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

gx = cv2.Sobel(img, cv2.CV_32F, 1, 0)
gy = cv2.Sobel(img, cv2.CV_32F, 0, 1)

edge = cv2.magnitude(gx, gy)
plt.imshow(edge, cmap='gray')
plt.show()
