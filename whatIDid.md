- Check viewer works. It's kind of slow on my laptop.
- Inspect data (png images - office?), traj file and ply files -> ply files very large
- traj.txt looks like a flattened transformM - try visualizing it

- The viewer is very slow, but I want to "probe" it with some simple data -> axes.ply (arrows along x, y, z)
- Looks like there is some turning with the current traj file, tried adding unit matrices and just translate along x/y/z, e.g. 1 0 0 1 0 1 0 0 0 0 1 0 0 0 0 1 - translation along x
- Y feels weird as it translates opposite to the axes (flipped?), X and Z move along the axes
- Viewer isn't slow, the plys are too big (~3M points per image) -> next step is definitely to downsample.

- So since I don't know target nor current CS and there is no way of finding out (I think?), downsampling is crucial to be able to iterate the changes relatively quickly. Both in terms of viewing the changes in Viewer and more importantly transforming the points to a "new" CS. Hopefully all input images are in same CS :)
- Talked to chatGPT about downsampling, said that random sampling will be fine for visual inspection. Try and see.
- Downsampled to 300k points, visually it still looks pretty good in the viewer and is also fast and responsive, structure seems to not be impacted.
- Looking at the images in the Viewer, image1 kind of creates confusion and from the visualization of traj.txt it seems like it is "further away" than image2 and image3 are. 2 and 3 are very "close" to eachother and also now I see they share some features. Probably remove 1 and try to align 2 and 3 on the common features (pen and shelf).

- Made code that applies transformations to plys and trajs -> takes about 32s (reasonable) for 2 downsampled images and traj -> Looks alright in the viewer.
- Ignoring image1 for now, focusing on 2 and 3, put axes.ply instead of image1 (maybe change the traj as well to center it?)
- Started flipping things in the Viewer and trying to align images 2 and 3.
