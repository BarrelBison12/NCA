import numpy as np
from scipy.optimize import differential_evolution

# Define the function
def func(point):
    x1, x2, x3, x4 = point
    return -np.sin(x1) * np.sqrt(x1) * np.sin(x2) * np.sqrt(x2) * np.sin(x3) * np.sqrt(x3) * np.sin(x4) * np.sqrt(x4)

# Define bounds for each variable
bounds = [(0, 10), (0, 10), (0, 10), (0, 10)]

# Use differential evolution to find the minimum
result = differential_evolution(func, bounds)

# Output the result
print("Minimum value:", result.fun)
print("Point of minimum:", result.x)
