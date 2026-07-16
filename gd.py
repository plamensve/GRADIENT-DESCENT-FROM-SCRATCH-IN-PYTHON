import numpy as np
import matplotlib.pyplot as plt

def y_function(x):
    return x ** 2

def y_derivative(x):
    return 2 * x

x = np.arange(-100, 100, 0.1)
y = y_function(x)

current_position = (90, y_function(90))
learning_rate = 0.05
tolerance = 1e-3

for iteration in range(1000):
    new_x = current_position[0] - learning_rate * y_derivative(current_position[0])
    new_y = y_function(new_x)

    if abs(new_x - current_position[0]) < tolerance:
        print(f"Stopped at iteration: {iteration}")
        break

    current_position = (new_x, new_y)



    plt.plot(x, y)
    plt.scatter(current_position[0], current_position[1], color='red')
    plt.pause(0.001)
    plt.clf()