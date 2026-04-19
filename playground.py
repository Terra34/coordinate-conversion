import numpy as np
from transformations import *
from plyIO import *
import shutil

def generate_all_48():
    import itertools
    transforms = []

    for perm in itertools.permutations(range(3)):          # 6 permutations
        for signs in itertools.product([-1, 1], repeat=3): # 8 sign combos
            R = np.zeros((3, 3))

            for i in range(3):
                R[i, perm[i]] = signs[i]

            transforms.append(R)

    return transforms


if __name__ == "__main__":
    import time

    # TRANSFORMS = generate_all_48()

    start = time.time()
    # i = 39
    # print(f"Transform #{i+1}...")
    # print(TRANSFORMS[i])
    # C = TRANSFORMS[i]

    #T_second = np.array([[0., 0., 1.], [1., 0., 0.], [0., 1., 0.]])
    T_best = np.array([[-1., 0., 0.], [0., 0., 1.], [0., 1., 0.]])
    C = flipZ() @ T_best

    # downsample_ply_random("input/image1.ply", "downsampled/smaller/image1.ply", target_n=50_000)
    # downsample_ply_random("input/image2.ply", "downsampled/smaller/image2.ply", target_n=50_000)
    # downsample_ply_random("input/image3.ply", "downsampled/smaller/image3.ply", target_n=50_000)

    #transform_ply("input/axes.ply", "output/image1.ply", C)
    transform_ply("downsampled/smaller/image1.ply", "output/image1.ply", C)
    transform_ply("downsampled/smaller/image2.ply", "output/image2.ply", C)
    transform_ply("downsampled/smaller/image3.ply", "output/image3.ply", C)
    transform_traj("input/traj.txt", "output/traj.txt", C)


    # copy to relevant folders
    shutil.copy2("output/traj.txt", "../../Linux/ComputerVisionAssignment_Data/StreamingAssets/traj.txt")
    shutil.copy2("output/image1.ply", "../../Linux/ComputerVisionAssignment_Data/StreamingAssets/Points/image1.ply")
    shutil.copy2("output/image2.ply", "../../Linux/ComputerVisionAssignment_Data/StreamingAssets/Points/image2.ply")
    shutil.copy2("output/image3.ply", "../../Linux/ComputerVisionAssignment_Data/StreamingAssets/Points/image3.ply")
    end = time.time()

    print(f"Took {end - start} seconds")