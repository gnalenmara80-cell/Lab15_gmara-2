"""
Lab 15 - Cubic Number Plots
Author: Gnalen Mara
Purpose: Plot the first five cubes and the first 5000 cubes using matplotlib.
Date: 04/30/2026
"""

import matplotlib.pyplot as plt

# Part 1: First 5 Cubes
x_values_5 = [1, 2, 3, 4, 5]
y_values_5 = [1, 8, 27, 64, 125]

plt.figure()
plt.plot(x_values_5, y_values_5)
plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")
plt.savefig("cubes_5.png")
plt.close()

# Part 2: First 5000 Cubes
x_values_5000 = list(range(1, 5001))
y_values_5000 = [x**3 for x in x_values_5000]

plt.figure()
plt.plot(x_values_5000, y_values_5000)
plt.title("First 5000 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")
plt.savefig("cubes_5000.png")
plt.close()

