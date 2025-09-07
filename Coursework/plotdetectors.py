import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import ast

# Read data from 'detector.txt' file
data = []
with open('detector.txt', 'r') as file:
    for line in file:
        line = line.strip()
        if line.startswith('[') and (line.endswith(',') or line.endswith(']')):
            # Remove the trailing comma and parse the list
            coords = ast.literal_eval(line.rstrip(','))
            data.append(coords)

# Convert data to numpy array and extract columns
data = np.array(data)
x = data[:, 0]
y = data[:, 1]
z = data[:, 2]
radii = data[:, 3]

# Create 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Function to plot a sphere
def plot_sphere(ax, x0, y0, z0, r0):
    u = np.linspace(0, 2 * np.pi, 20)
    v = np.linspace(0, np.pi, 20)
    xs = x0 + r0 * np.outer(np.cos(u), np.sin(v))
    ys = y0 + r0 * np.outer(np.sin(u), np.sin(v))
    zs = z0 + r0 * np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_surface(xs, ys, zs, color='b', alpha=0.3)

# Plot each sphere
for xi, yi, zi, ri in zip(x, y, z, radii):
    plot_sphere(ax, xi, yi, zi, ri)

# Set labels
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

plt.show()