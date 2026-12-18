"""A5. 2D rotation"""

import numpy as np
import matplotlib.pyplot as plt

# Repeat the first point to close the triangle.
x = np.array([1, 4, 2, 1])
y = np.array([1, 1, 3, 1])

angle = float(input('Angle in degrees: '))
a = np.radians(angle)
c = np.cos(a)
s = np.sin(a)
x1 = x*c - y*s
y1 = x*s + y*c

plt.plot(x, y, 'b--', label='Original')
plt.plot(x1, y1, 'ro-', label='Transformed')
plt.legend()

plt.axis('equal')
plt.show()
