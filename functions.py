import numpy as np
import cv2
import matplotlib.pyplot as plt
import pandas as pd
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import open3d as o3d


def stretch(X,a,b):
    res = X @ np.array([[a, 0],
                        [0, b]])
    print("Stretch:\n", res)
    return res

def shear(X,a,b):
    res = X @ np.array([[1, a],
                        [b, 1]])
    print("Shear:\n", res)
    return res

def reflection(X,a,b):
    res = X @ (1/(np.pow(a, 2) + np.pow(b, 2)) * np.array([[np.pow(a,2) - np.pow(b,2), 2*a*b],
                                                           [2*a*b, np.pow(b,2) - np.pow(a,2)]]))
    print("Reflection:\n", res)
    return res

def rotation(X, theta):
    res = X @ np.array([[np.cos(theta), -np.sin(theta)],
                        [np.sin(theta), np.cos(theta)]])
    print("Rotation:\n", res)
    return res

def divider(polygon_shape):
    x_coord = polygon_shape[:, 0]
    y_coord = polygon_shape[:, 1]
    return x_coord, y_coord

# used AI to create polygon points
detailed_polygon_list = [
    # 1. Base (Wide)
    [-3.0, 0.0],
    [3.0, 0.0],

    # 2. Right Side (Tall, straight section)
    [3.5, 1.0],
    [3.5, 3.0],

    # 3. Top Section (Curved peak)
    [3.0, 3.5],
    [2.0, 3.8],
    [1.0, 4.0],  # Highest Point
    [0.0, 4.0],
    [-1.0, 3.9],
    [-2.0, 3.7],

    # 4. Left Shoulder (Sharp corner)
    [-3.0, 3.0],

    # 5. Inner Curve / Indent (Concave section)
    [-3.5, 2.5],
    [-4.0, 1.5],
    [-3.5, 1.0],

    # 6. Center Segment (Complex)
    [-2.5, 1.0],
    [-1.5, 2.0],
    [0.0, 2.5],
    [1.5, 2.0],
    [2.0, 1.5],

    # 7. Mid-Right Indent (Demonstrates reflection/shear well)
    [2.5, 1.0],
    [2.8, 0.5],

    # 8. Close the shape back to the base
    [2.0, 0.2],
    [1.0, 0.1],
    [0.5, 0.0],
    [-0.5, 0.0],
    [-1.5, 0.1],
    [-2.5, 0.2],

    # Final point to ensure closure
    [-3.0, 0.0]
]

polygon_shape = np.array(detailed_polygon_list)

def rotate_xy(X, theta):
    res = X @ np.array([[np.cos(theta), -np.sin(theta), 0],
                        [np.sin(theta), np.cos(theta), 0],
                        [0, 0, 1]])
    print("XY rotation: \n", res)
    return res

def rotate_yz(X, theta):
    res = X @ np.array([[1, 0, 0],
                        [0, np.cos(theta), -np.sin(theta)],
                        [0, np.sin(theta), np.cos(theta)]])
    print("YZ rotation: \n", res)
    return res

def rotate_xz(X, theta):
    res = X @ np.array([[np.cos(theta), 0, -np.sin(theta)],
                        [0, 1, 0],
                        [np.sin(theta), 0, np.cos(theta)]])
    print("XZ rotation: \n", res)
    return res

def read_off(filename: str):
    with open(filename, 'r') as f:
        if 'OFF' != f.readline().strip():
            raise ValueError('Not a valid OFF header')
        n_verts, n_faces, _ = map(int, f.readline().strip().split())
        verts = [list(map(float, f.readline().strip().split())) for _ in range(n_verts)]
        faces = [list(map(int, f.readline().strip().split())) for _ in range(n_faces)]
        return np.array(verts), faces

def plot_off(vertices, faces):
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')
    mesh = Poly3DCollection([vertices[face] for face in faces], alpha=0.3, edgecolor='k')
    ax.add_collection3d(mesh)
    ax.scatter(vertices[:, 0], vertices[:, 1], vertices[:, 2], s=2, c='r')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_xlim([-5, 5])
    ax.set_ylim([-5, 5])
    ax.set_zlim([-5, 5])
    #ax.auto_scale_xyz(vertices[:, 0], vertices[:, 1], vertices[:, 2])
    plt.show()


def visualize_off(vertices, faces):
    vertices_np = np.asarray(vertices, dtype=np.float64)
    faces_np = np.asarray(faces, dtype=np.int32)
    faces_triangles = faces_np[:, 1:]
    mesh = o3d.geometry.TriangleMesh()
    mesh.vertices = o3d.utility.Vector3dVector(vertices_np)
    mesh.triangles = o3d.utility.Vector3iVector(faces_triangles)
    mesh.compute_vertex_normals()
    o3d.visualization.draw_geometries([mesh])