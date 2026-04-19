import numpy as np
import matplotlib.pyplot as plt


def plot_trajectory(positions):
    # Plot the positions!
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    ax.scatter(
        positions[:, 0],
        positions[:, 1],
        positions[:, 2],
        s=80,
        c="red",
        label="Cam pos"
    )

    ax.plot(
        positions[:, 0],
        positions[:, 1],
        positions[:, 2],
        linestyle="--"
    )

    ax.set_xlabel("X")
    ax.set_xlabel("Y")
    ax.set_xlabel("Z")
    ax.set_title("Camera trajectory")

    # Add origin reference
    origin = [0, 0, 0]
    ax.quiver(*origin, 1, 0, 0, color="r", linewidth=2)
    ax.quiver(*origin, 0, 1, 0, color="g", linewidth=2)
    ax.quiver(*origin, 0, 0, 1, color="b", linewidth=2)

    ax.text(1, 0, 0, "X", color="r")
    ax.text(0, 1, 0, "Y", color="g")
    ax.text(0, 0, 1, "Z", color="b")

    for T in transforms:
        pos = T[:3, 3]
        R = T[:3, :3]

        forward = R @ np.array([0, 0, -1])
        ax.quiver(pos[0], pos[1], pos[2], forward[0], forward[1], forward[2], length=0.2, color="black")

    ax.legend()
    plt.show()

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

    plot_trajectory(positions)