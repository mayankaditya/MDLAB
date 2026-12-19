import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("SQEMAP")
ne = int(np.argmax(np.diff(data[:, 0]) < 0)) + 1   # energies per |Q| range
nq = len(data) // ne
sqe = data[: nq * ne, 1].reshape(nq, ne)
q = 0.2 + 0.2 * np.arange(nq + 1)
de = data[1, 0] - data[0, 0]
e = np.arange(ne + 1) * de
plt.pcolormesh(q, e, np.log10(sqe.T + 1e-9), vmin=0, vmax=5)
plt.ylim(0, 80)
plt.xlabel("|Q| (1/Angstrom)")
plt.ylabel("Energy (meV)")
plt.colorbar(label="log10 S(Q,E)")
plt.savefig("SQE_powder.png", dpi=200, bbox_inches="tight")
