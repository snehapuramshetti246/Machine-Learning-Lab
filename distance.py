import numpy as np

x1, y1 = 1, 1
x2, y2 = 4, 5

distance = np.sqrt((x2-x1)**2 + (y2-y1)**2)

print("Euclidean Distance:", distance)