import numpy as np
import matplotlib.pyplot as plt

point = 2                             # number of the ACOUSTIC#### file
data = np.loadtxt(f"ACOUSTIC{point:04d}")
plt.plot(data[:, 0], data[:, 1], label="Transverse")
plt.plot(data[:, 0], data[:, 2], label="Longitudinal")
plt.xlim(0, 80)
plt.ylim(0)
plt.xlabel("Energy (meV)")
plt.ylabel("S(Q,E) (arb. units)")
plt.legend(frameon=False)
plt.savefig("SQE_acoustic_grid.png", dpi=200, bbox_inches="tight")
