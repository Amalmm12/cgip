"""B7. Translation"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

h, w = img.shape

M = np.float32([[1, 0, 50],
                [0, 1, 30]])

result = cv2.warpAffine(img, M, (w, h))
plt.imshow(result, cmap='gray')
plt.show()
