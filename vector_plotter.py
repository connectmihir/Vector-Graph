import matplotlib.pyplot as plt

# Take input for Vector 1
v1x = float(input("Enter X component of Vector 1: "))
v1y = float(input("Enter Y component of Vector 1: "))

# Take input for Vector 2
v2x = float(input("Enter X component of Vector 2: "))
v2y = float(input("Enter Y component of Vector 2: "))

# Plot the vectors
plt.figure()
plt.quiver(0, 0, v1x, v1y, angles='xy', scale_units='xy', scale=1, color='r', label='Vector 1')
plt.quiver(0, 0, v2x, v2y, angles='xy', scale_units='xy', scale=1, color='b', label='Vector 2')
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.grid(True)
plt.legend()
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Vector Plot')

plt.show()
