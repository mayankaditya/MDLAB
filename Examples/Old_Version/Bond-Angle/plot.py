import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("BONDANGLE.DAT")
for column, label in enumerate(['S-P-S', 'S-Na-S'], start=1):
    plt.plot(data[:, 0], data[:, column], label=label)
plt.xlim(0, 180)
plt.ylim(0)
plt.xlabel("Angle (degrees)")
plt.ylabel("Intensity (arb. units)")
plt.legend(frameon=False)
plt.savefig("Bond_Angle.png", dpi=200, bbox_inches="tight")
