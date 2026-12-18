"""B5. Laplacian sharpening"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

lap = cv2.Laplacian(img, cv2.CV_32F)
sharp = np.clip(img - lap, 0, 255)

plt.imshow(np.abs(lap), cmap='gray')
plt.show()
plt.imshow(sharp, cmap='gray')
plt.show()
