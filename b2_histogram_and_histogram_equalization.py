"""B2. Histogram and histogram equalization"""

import cv2
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

equal = cv2.equalizeHist(img)

for pic in [img, equal]:
    plt.imshow(pic, cmap='gray', vmin=0, vmax=255)
    plt.show()
    plt.hist(pic.ravel(), bins=256, range=(0, 256))
    plt.show()
