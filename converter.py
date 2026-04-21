import argparse
import numpy as np
from pathlib import Path
from plyIO import transform_ply, transform_traj

from transformations import rotY


def parse_args():
    parser = argparse.ArgumentParser(
        description="Apply transformations to PLY files and a trajectory file"
    )

    # N ply files
    parser.add_argument(
        "--ply",
        nargs="+",  # one or more
        required=True,
        help="Input PLY image files (one or more)"
    )

    # One traj file
    parser.add_argument(
        "--traj",
        required=True,
        help="Input trajectory file (traj.txt)"
    )
    parser.add_argument(
        "--out-dir",
        default="output",
        help="Output directory (default: output)"
    )

    return parser.parse_args()


def main():
    args = parse_args()

    ply_files = [Path(p) for p in args.ply]
    traj_file = Path(args.traj)
    out_dir = Path(args.out_dir)

    for p in ply_files:
        if not p.exists():
            raise FileNotFoundError(f"PLY file not found: {p}")

    if not traj_file.exists():
        raise FileNotFoundError(f"Trajectory file not found: {traj_file}")

    out_dir.mkdir(parents=True, exist_ok=True)

    # Should check traj file has N lines (N = num ply images)

    T = np.array([[1., 0., 0.], [0., 0., -1.], [0., 1., 0.]])

    print(f"Converting {traj_file.name}...")
    transform_traj(traj_file, out_dir / traj_file.name, T)
    for p in ply_files:
        print(f"Converting {p.name}...")
        transform_ply(p, out_dir / p.name, T @ rotY(180))

    print("Output dir:", out_dir)


if __name__ == "__main__":
    main()