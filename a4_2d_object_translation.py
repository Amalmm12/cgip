"""A4. 2D translation"""

import numpy as np
import matplotlib.pyplot as plt

# Repeat the first point to close the triangle.
x = np.array([1, 4, 2, 1])
y = np.array([1, 1, 3, 1])

tx = float(input('Move along x: '))
ty = float(input('Move along y: '))
x1 = x + tx
y1 = y + ty

plt.plot(x, y, 'b--', label='Original')
plt.plot(x1, y1, 'ro-', label='Transformed')
plt.legend()

plt.axis('equal')
plt.show()
