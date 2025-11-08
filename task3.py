import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from functions import *


vertices, faces = (read_off("/Users/ksyusha/Downloads/archive (1)/ModelNet40/bottle/train/bottle_0001.off"))
print("Shape", vertices.shape)
print("Faces", faces[:3])
print("Vertices", vertices)
plot_off(vertices, faces)

#visualize_off(vertices, faces)

vase_1 = rotate_xy(vertices, 60)
plot_off(vase_1, faces)
#visualize_off(vase_1, faces)

vase_2 = rotate_xz(vase_1, -180)
plot_off(vase_2, faces)
#visualize_off(vase_2, faces)

vase_3 = rotate_yz(vase_2, 90)
plot_off(vase_3, faces)
#visualize_off(vase_3, faces)