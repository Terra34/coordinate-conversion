import numpy as np
from plot_trajectory import plot_trajectory

if __name__ == "__main__":
    with open("input/traj.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]

    transforms = []
    positions = []
    for line in lines:
        values = list(map(float, line.split()))
        
        T = np.array(values).reshape(4,4)
        transforms.append(T)

        positions.append(T[0:3, 3])
    positions = np.array(positions)

    plot_trajectory(positions, transforms)