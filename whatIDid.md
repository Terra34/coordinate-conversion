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

- After 30ish minutes I gave up trying to "eyeball it" and figured it would be better to "brute-force" it since its only 48 options for the transformations (handedness, flipping, swaping etc. without translation or non90 degree rotation)
- Downsampled more aggressively to 50k points, which cut the execution time to ~5s (only image 2&3)
- Iterated through all 48 options -> none looked even close to correct -> checked for bugs in code
- Used basis change for pose -> wrong, instead just apply the transformation (same as points)
- Iterated through all 48 options again -> Found 4 candidates -> decided for 2 best -> decided for best alignment, even though it looks upside down in the viewer!

- Managed to flip the view upside down, though I don't really understand why.
- The idea was: poses and images behave in different ways (y-axis missmatch from the probe test), so I thought about flipping Y only for the images, but not the poses (C @ flipY() for images, C for poses). I thought this should work because everything would be aligned between poses and images then (handedness and axes orientation), but didn't.
- Tried flipping Y after the "shared" transformation (flipY() @ C) but that didn't work either - not sure if it even makes sense.
- Tried flipping X and Z - nothing good.
- Didn't want to rotate since that keeps handedness (which is currently different for pose and image), but tried anyway
- Rotating around Y 180\* before C got a result that is identical to provided solution image
