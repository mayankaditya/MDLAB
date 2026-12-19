import numpy as np
import matplotlib.pyplot as plt

point = 1                             # Q point to plot, counting from 0
data = np.loadtxt("ACOUSTIC")
ne = int(np.argmax(np.diff(data[:, 0]) < 0)) + 1   # energies per Q point
spectrum = data[point * ne : (point + 1) * ne]
plt.plot(spectrum[:, 0], spectrum[:, 1], label="Transverse")
plt.plot(spectrum[:, 0], spectrum[:, 2], label="Longitudinal")
plt.xlim(0, 80)
plt.ylim(0)
plt.xlabel("Energy (meV)")
plt.ylabel("S(Q,E) (arb. units)")
plt.legend(frameon=False)
plt.savefig("SQE_acoustic.png", dpi=200, bbox_inches="tight")
