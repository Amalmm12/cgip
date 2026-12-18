"""B4. Prewitt edge detection"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

k = np.float32([[-1, 0, 1],
                [-1, 0, 1],
                [-1, 0, 1]])

gx = cv2.filter2D(img, cv2.CV_32F, k)
gy = cv2.filter2D(img, cv2.CV_32F, k.T)

edge = cv2.magnitude(gx, gy)
plt.imshow(edge, cmap='gray')
plt.show()
