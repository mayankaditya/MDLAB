import numpy as np
import matplotlib.pyplot as plt

name = "VANHOVE_SELF_Na"
with open(name) as f:
    times = [t.split(")")[0].strip() for t in f.readline().split("t=")[1:]]
data = np.loadtxt(name)
for column, time in enumerate(times, start=1):
    if column == 1:
        continue                      # t = 0 is a spike at r = 0
    plt.plot(data[1:, 0], data[1:, column], label=time)
plt.xlim(0, 5)
plt.ylim(0)
plt.xlabel("r (Angstrom)")
plt.ylabel("Self part, Na")
plt.legend(frameon=False)
plt.savefig("Van_Hove.png", dpi=200, bbox_inches="tight")
