"""B8. Rotation"""

import cv2
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

h, w = img.shape

M = cv2.getRotationMatrix2D((w/2, h/2), 45, 1)
result = cv2.warpAffine(img, M, (w, h))

plt.imshow(result, cmap='gray')
plt.show()
