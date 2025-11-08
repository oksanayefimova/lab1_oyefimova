from functions import *
import numpy as np
import matplotlib.pyplot as plt

batman_stretched = stretch(polygon_shape, 1, 0.5)
batman_sheared = shear(polygon_shape, 1, 0.5)
batman_reflected = reflection(polygon_shape, -1, 0)
batman_rotated = rotation(polygon_shape, 45)

fig, axes = plt.subplots(2,2, figsize=(8,8), sharex=True, sharey=True)
axes[0, 0].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle ='--', label ='original')
axes[0, 0].plot(divider(batman_stretched)[0], divider(batman_stretched)[1], color='red', label ='stretched')
axes[0, 0].grid(True)
axes[0, 0].set_aspect('equal', adjustable='box')
axes[0, 0].set_title('stretched')

axes[0, 1].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle ='--', label ='original')
axes[0, 1].plot(divider(batman_sheared)[0], divider(batman_sheared)[1], color='orange', label ='sheared')
axes[0, 1].grid(True)
axes[0, 1].set_aspect('equal', adjustable='box')
axes[0, 1].set_title('sheared')

axes[1, 0].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle ='--', label ='original')
axes[1, 0].plot(divider(batman_reflected)[0], divider(batman_reflected)[1], color='green', label ='reflected')
axes[1, 0].grid(True)
axes[1, 0].set_aspect('equal', adjustable='box')
axes[1, 0].set_title('reflected')

axes[1, 1].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle ='--', label ='original')
axes[1, 1].plot(divider(batman_rotated)[0], divider(batman_rotated)[1], color='blue', label ='rotated')
axes[1, 1].grid(True)
axes[1,1].set_aspect('equal', adjustable='box')
axes[1,1 ].set_title('rotated')

fig.suptitle('Task 1', fontsize=20, fontweight='bold')
fig.tight_layout()
plt.show()
