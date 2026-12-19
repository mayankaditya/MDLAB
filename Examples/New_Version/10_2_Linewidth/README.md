# Phonon linewidths, time domain

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames. The phonon file was made with phonopy from force constants of the same trajectory.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |
| `band.yaml` | Phonopy output with eigenvectors and group velocities, 4 q-points |
| `INP_EV` | Number of q-points, atoms in the unit cell, phonopy file, file type (0 = `band.yaml`, 1 = `mesh.yaml`), temperature (K), first q-point |

## Run

```bash
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=512M
ulimit -s unlimited
mpirun -np 1 /path/to/TMDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `KAPPA_LIFE` | Energy, FWHM (meV), lifetime (ps) and related values of each mode |
| `EVP_####, FIT_####` | Decay in time of each mode, and the fit |
| `KAPPA_VS_E, KAPPA_VS_L` | Cumulative thermal conductivity |

This 20 ps trajectory is too short for reliable linewidths. Use it to check your setup.

Line 9 of `INP_MDLAB` sets a small broadening of 0.05 meV. A larger value also widens the phonon lines and makes the lifetimes and thermal conductivity too small.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-10-phonon-linewidth-and-thermal-conductivity).
