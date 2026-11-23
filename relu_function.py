import numpy as np
import matplotlib.pyplot as plt

def relu(z):
    return np.maximum(0, z)

z = np.arange(-10, 11)
output = relu(z)

print("Input: ", z)
print("Output:", output)

# plt.plot(z, output)
# plt.xlabel("Input z")
# plt.ylabel("ReLU(z)")
# plt.title("ReLU Activation Function")
# plt.grid(True)
# plt.show()