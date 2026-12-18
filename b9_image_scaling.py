"""B9. Scaling"""

import cv2
import matplotlib.pyplot as plt

img = cv2.imread('image.jpg', 0)
if img is None:
    raise FileNotFoundError('Check the path to image.jpg or supply a readable photo.')

result = cv2.resize(img, None, fx=0.5, fy=0.5)

print(img.shape, result.shape)
plt.imshow(result, cmap='gray')
plt.show()
