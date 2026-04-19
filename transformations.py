import numpy as np

'''
    Some basic transformations, fliping, swapping and rotating
'''
def I() -> np.ndarray:
    return np.eye(3, dtype=np.float64)

def flipX() -> np.ndarray:
    return np.diag([-1.0,  1.0,  1.0]).astype(np.float64)

def flipY() -> np.ndarray:
    return np.diag([ 1.0, -1.0,  1.0]).astype(np.float64)

def flipZ() -> np.ndarray:
    return np.diag([ 1.0,  1.0, -1.0]).astype(np.float64)

def swapXY() -> np.ndarray:
    # (x,y,z) -> (y,x,z)
    return np.array([[0,1,0],
                    [1,0,0],
                    [0,0,1]], dtype=np.float64)

def swapXZ() -> np.ndarray:
    # (x,y,z) -> (z,y,x)
    return np.array([[0,0,1],
                    [0,1,0],
                    [1,0,0]], dtype=np.float64)

def swapYZ() -> np.ndarray:
    # (x,y,z) -> (x,z,y)
    return np.array([[1,0,0],
                    [0,0,1],
                    [0,1,0]], dtype=np.float64)

def rotX(deg: float) -> np.ndarray:
    a = np.deg2rad(deg)
    c, s = np.cos(a), np.sin(a)
    return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)

def rotY(deg: float) -> np.ndarray:
    a = np.deg2rad(deg)
    c, s = np.cos(a), np.sin(a)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)

def rotZ(deg: float) -> np.ndarray:
    a = np.deg2rad(deg)
    c, s = np.cos(a), np.sin(a)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

'''    
    Apply basis change to points:
        p_new = C @ p_old
'''
def apply_to_points(points_xyz: np.ndarray, C: np.ndarray) -> np.ndarray:
    if points_xyz.ndim != 2 or points_xyz.shape[1] != 3:
        raise ValueError("points_xyz must be Nx3")
    return points_xyz @ C.T # (N, 3) @ (3, 3)


'''
    Apply basis change to pose.
'''
def apply_to_pose(T: np.ndarray, C: np.ndarray) -> np.ndarray:
    # get rot and trans parts from transformM
    R = T[:3,:3]
    t = T[:3, 3]

    # apply C
    Rn = C @ R @ C.T
    tn = C @ t

    # build new transformM
    Tout = np.eye(4, dtype=np.float64)
    Tout[:3,:3] = Rn
    Tout[:3, 3] = tn
    return Tout
