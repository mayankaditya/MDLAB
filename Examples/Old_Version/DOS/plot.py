import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("NWDOS")
for column, label in enumerate(['Na', 'P', 'S', 'Total'], start=1):
    plt.plot(data[:, 0], data[:, column], label=label)
plt.xlim(0, 80)
plt.ylim(0)
plt.xlabel("Energy (meV)")
plt.ylabel("Neutron-weighted DOS (arb. units)")
plt.legend(frameon=False)
plt.savefig("DOS.png", dpi=200, bbox_inches="tight")
