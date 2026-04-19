import numpy as np
from plyfile import PlyData, PlyElement
from transformations import apply_to_points, apply_to_pose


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


def transform_ply(in_path: str, out_path: str, C: np.ndarray):
    ply = PlyData.read(in_path)
    v = ply["vertex"].data

    points = np.vstack([v["x"], v["y"], v["z"]]).T

    transformed = apply_to_points(points, C)

    v_new = v.copy()

    v_new["x"] = transformed[:, 0].astype(v["x"].dtype)
    v_new["y"] = transformed[:, 1].astype(v["y"].dtype)
    v_new["z"] = transformed[:, 2].astype(v["z"].dtype)

    new_elements = []
    for el in ply.elements:
        if el.name == "vertex":
            new_elements.append(PlyElement.describe(v_new, "vertex"))
        else:
            new_elements.append(el)

    PlyData(
        new_elements,
        text=ply.text,
        byte_order=ply.byte_order
    ).write(out_path)


def transform_traj(in_path: str, out_path: str, C: np.ndarray):
    Ts = []
    with open(in_path, "r") as f:
        for line in f:
            if not line.strip():
                continue

            vals = np.fromstring(line, sep=" ", dtype=np.float64)
            T = vals.reshape(4, 4)

            Ts.append(apply_to_pose(T, C))

    with open(out_path, "w") as f:
        for T in Ts:
            f.write(" ".join(f"{v:.18e}" for v in T.flatten()) + "\n")
