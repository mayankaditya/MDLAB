import numpy as np
import matplotlib.pyplot as plt

q, intensity = np.loadtxt("POWDER_DIFFRACTION.DAT", usecols=(0, 1), unpack=True)
plt.plot(q, intensity)
plt.xlim(1, 5)
plt.ylim(0)
plt.xlabel("|Q| (1/Angstrom)")
plt.ylabel("Intensity (arb. units)")
plt.savefig("Diffraction.png", dpi=200, bbox_inches="tight")
