- Check viewer works. It's kind of slow on my laptop.
- Inspect data (png images - office?), traj file and ply files -> ply files very large
- traj.txt looks like a flattened transformM - try visualizing it

- The viewer is very slow, but I want to "probe" it with some simple data -> axes.ply (arrows along x, y, z)
- Looks like there is some turning with the current traj file, tried adding unit matrices and just translate along x/y/z, e.g. 1 0 0 1 0 1 0 0 0 0 1 0 0 0 0 1 - translation along x
- Y feels weird as it translates opposite to the axes (flipped?), X and Z move along the axes
- Viewer isn't slow, the plys are too big (~3M points per image) -> next step is definitely to downsample.
