"""A2. Bresenham line drawing"""

import matplotlib.pyplot as plt

x = int(input('Start x: '))
y = int(input('Start y: '))
x2 = int(input('End x: '))
y2 = int(input('End y: '))

dx = abs(x2 - x)
dy = abs(y2 - y)
sx = 1 if x < x2 else -1
sy = 1 if y < y2 else -1
err = dx - dy

while True:
    plt.plot(x, y, 'ko')
    if x == x2 and y == y2:
        break

    e = 2 * err
    if e > -dy:
        err -= dy
        x += sx
    if e < dx:
        err += dx
        y += sy

plt.axis('equal')
plt.show()
