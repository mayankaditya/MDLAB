import numpy as np
import matplotlib.pyplot as plt

shell = "05"                          # 05 covers |Q| = 1.0 to 1.2 1/Angstrom
for name, label in [("ISQWTOT", "Incoherent"), ("CSQWTOT", "Coherent")]:
    data = np.loadtxt(name + shell)
    plt.semilogy(data[1:, 0], data[1:, -1], label=label)
plt.xlim(0, 10)
plt.xlabel("Energy (meV)")
plt.ylabel("S(Q,E) (arb. units)")
plt.legend(frameon=False)
plt.savefig("QENS.png", dpi=200, bbox_inches="tight")
