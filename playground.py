import numpy as np
from transformations import flipZ
from plyIO import *

if __name__ == "__main__":
    import time

    start = time.time()
    C = flipZ()

    transform_ply("downsampled/image2.ply", "output/image2.ply", C)
    transform_ply("downsampled/image3.ply", "output/image3.ply", C)
    transform_traj("input/traj.txt", "output/traj.txt", C)
    end = time.time()

    print(f"Took {end - start} seconds")