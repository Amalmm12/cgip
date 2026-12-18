"""B1. Grayscale, binary and RGB"""

import cv2
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg')
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(gray, cmap='gray')
plt.show()
plt.imshow(binary, cmap='gray')
plt.show()
plt.imshow(rgb)
plt.show()
