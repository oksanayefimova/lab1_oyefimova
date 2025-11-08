from functions import *
import matplotlib.pyplot as plt


fig, axes = plt.subplots(4,3, figsize = (8,8), sharex=True, sharey=True)
print(polygon_shape)
axes[0, 0].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='orange')
axes[0, 0].grid(True)
axes[0, 0].set_aspect('equal', adjustable='box')
axes[0, 0].set_title('1.1')

batman_22 = rotation(polygon_shape, 180)
axes[1, 0].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle='--')
axes[1, 0].plot(divider(batman_22)[0], divider(batman_22)[1], color='orange')
axes[1, 0].grid(True)
axes[1, 0].set_aspect('equal', adjustable='box')
axes[1, 0].set_title('1.2')

batman_23 = shear(batman_22, 2, 4)
axes[2, 0].plot(divider(batman_22)[0], divider(batman_22)[1], color='grey', linestyle='--')
axes[2, 0].plot(divider(batman_23)[0], divider(batman_23)[1], color='orange')
axes[2, 0].grid(True)
axes[2, 0].set_aspect('equal', adjustable='box')
axes[2, 0].set_title('1.3')

batman_24 = stretch(batman_23, 2, 0.5)
axes[3, 0].plot(divider(batman_23)[0], divider(batman_23)[1], color='grey', linestyle='--')
axes[3, 0].plot(divider(batman_24)[0], divider(batman_24)[1], color='orange')
axes[3, 0].grid(True)
axes[3, 0].set_aspect('equal', adjustable='box')
axes[3, 0].set_title('1.4')


print(polygon_shape)
axes[0, 1].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='red')
axes[0, 1].grid(True)
axes[0, 1].set_aspect('equal', adjustable='box')
axes[0, 1].set_title('2.1')

batman_12 = stretch(polygon_shape, 2, 0.5)
axes[1, 1].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle='--')
axes[1, 1].plot(divider(batman_12)[0], divider(batman_12)[1], color='red')
axes[1, 1].grid(True)
axes[1, 1].set_aspect('equal', adjustable='box')
axes[1, 1].set_title('2.2')

batman_13 = rotation(batman_12, 180)
axes[2, 1].plot(divider(batman_12)[0], divider(batman_12)[1], color='grey', linestyle='--')
axes[2, 1].plot(divider(batman_13)[0], divider(batman_13)[1], color='red')
axes[2, 1].grid(True)
axes[2, 1].set_aspect('equal', adjustable='box')
axes[2, 1].set_title('2.3')

batman_14 = shear(batman_13, 2, 4)
axes[3, 1].plot(divider(batman_13)[0], divider(batman_13)[1], color='grey', linestyle='--')
axes[3, 1].plot(divider(batman_14)[0], divider(batman_14)[1], color='red')
axes[3, 1].grid(True)
axes[3, 1].set_aspect('equal', adjustable='box')
axes[3, 1].set_title('2.4')


print(polygon_shape)
axes[0, 2].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='violet')
axes[0, 2].grid(True)
axes[0, 2].set_aspect('equal', adjustable='box')
axes[0, 2].set_title('3.1')

batman_32 = shear(polygon_shape, 2, 4)
axes[1, 2].plot(divider(polygon_shape)[0], divider(polygon_shape)[1], color='grey', linestyle='--')
axes[1, 2].plot(divider(batman_32)[0], divider(batman_32)[1], color='violet')
axes[1, 2].grid(True)
axes[1, 2].set_aspect('equal', adjustable='box')
axes[1, 2].set_title('3.2')

batman_33 = stretch(batman_32, 2, 0.5)
axes[2, 2].plot(divider(batman_32)[0], divider(batman_32)[1], color='grey', linestyle='--')
axes[2, 2].plot(divider(batman_33)[0], divider(batman_33)[1], color='violet')
axes[2, 2].grid(True)
axes[2, 2].set_aspect('equal', adjustable='box')
axes[2, 2].set_title('3.3')

batman_34 = rotation(batman_33, 180)
axes[3, 2].plot(divider(batman_33)[0], divider(batman_33)[1], color='grey', linestyle='--')
axes[3, 2].plot(divider(batman_34)[0], divider(batman_34)[1], color='violet')
axes[3, 2].grid(True)
axes[3, 2].set_aspect('equal', adjustable='box')
axes[3, 2].set_title('3.4')

plt.suptitle('Task 2', fontsize=20, fontweight='bold')
plt.tight_layout()
plt.show()





