import numpy as np
from plot_trajectory import plot_trajectory
from plyfile import PlyData, PlyElement

def load_ply_points(ply_path: str) -> tuple[PlyData, np.ndarray]:
    """
    Load PLY and return (PlyData, Nx3 float64 points).
    """
    ply = PlyData.read(ply_path)
    if "vertex" not in ply:
        raise ValueError("PLY has no 'vertex' element")
    v = ply["vertex"].data
    pts = np.vstack([v["x"], v["y"], v["z"]]).T.astype(np.float64)
    return ply, pts

def downsample_ply_random(in_path, out_path, target_n=500_000, seed=0):
    ply, _ = load_ply_points(in_path)
    v = ply["vertex"].data
    N = v.shape[0]

    rng = np.random.default_rng(seed)
    idx = rng.choice(N, size=target_n, replace=False)
    idx.sort()

    v_ds = v[idx]
    el = PlyElement.describe(v_ds, "vertex")
    PlyData([el], text=True).write(out_path) # Viewer doesn't work with binary, keep text=True!

if __name__ == "__main__":
    TARGET = 300_000
    for image in ["image1.ply", "image2.ply", "image3.ply"]:
        print(f"Downsampling {image} to {TARGET} points...")
        downsample_ply_random(f"input/{image}", f"downsampled/{image}", target_n=TARGET)
    