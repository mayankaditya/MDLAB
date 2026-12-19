import numpy as np
import matplotlib.pyplot as plt

name = "VANHOVE_PAIR_Na-Na"
with open(name) as f:
    times = [t.split(")")[0].strip() for t in f.readline().split("t=")[1:]]
data = np.loadtxt(name)
for column, time in enumerate(times, start=1):
    plt.plot(data[:, 0], data[:, column], label=time)
plt.xlim(0, 8)
plt.ylim(0)
plt.xlabel("r (Angstrom)")
plt.ylabel("Distinct part, Na-Na")
plt.legend(frameon=False)
plt.savefig("Van_Hove.png", dpi=200, bbox_inches="tight")
