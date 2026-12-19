import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("PDF.DAT")
for column, label in enumerate(['Na-Na', 'Na-P', 'Na-S', 'P-P', 'P-S', 'S-S'], start=1):
    plt.plot(data[:, 0], data[:, column], label=label)
plt.xlim(1, 8)
plt.ylim(0)
plt.xlabel("r (Angstrom)")
plt.ylabel("g(r) (arb. units)")
plt.legend(frameon=False)
plt.savefig("PDF.png", dpi=200, bbox_inches="tight")
