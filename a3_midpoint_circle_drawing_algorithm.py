"""A3. Midpoint circle"""

import matplotlib.pyplot as plt

xc = int(input('Centre x: '))
yc = int(input('Centre y: '))
r = int(input('Radius: '))
if r < 0:
    raise ValueError('Radius must be zero or greater.')

x, y = 0, r
p = 1 - r

while x <= y:
    plt.plot([xc+x, xc-x, xc+x, xc-x, xc+y, xc-y, xc+y, xc-y],
             [yc+y, yc+y, yc-y, yc-y, yc+x, yc+x, yc-x, yc-x], 'ko')
    x += 1
    if p < 0:
        p += 2*x + 1
    else:
        y -= 1
        p += 2*(x-y) + 1

plt.axis('equal')
plt.show()
