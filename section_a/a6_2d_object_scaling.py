"""A6. 2D scaling"""

import numpy as np
import matplotlib.pyplot as plt

# Repeat the first point to close the triangle.
x = np.array([1, 4, 2, 1])
y = np.array([1, 1, 3, 1])

sx = float(input('Scale along x: '))
sy = float(input('Scale along y: '))
x1 = x * sx
y1 = y * sy

plt.plot(x, y, 'b--', label='Original')
plt.plot(x1, y1, 'ro-', label='Transformed')
plt.legend()

plt.axis('equal')
plt.show()
