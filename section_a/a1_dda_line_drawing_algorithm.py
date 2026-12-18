"""A1. DDA line drawing"""

import matplotlib.pyplot as plt

x = int(input('Start x: '))
y = int(input('Start y: '))
x2 = int(input('End x: '))
y2 = int(input('End y: '))

dx = x2 - x
dy = y2 - y
steps = max(abs(dx), abs(dy), 1)
xi = dx / steps
yi = dy / steps

for i in range(steps + 1):
    plt.plot(round(x), round(y), 'ko')
    x += xi
    y += yi

plt.axis('equal')
plt.show()
