# S(Q,E) on a plane

Energy-resolved S(Q,E) on a grid of Q points in the (H H L) plane. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |
| `HKLPLANE` | Line 1: first direction, second direction, offset. Lines 2 and 3: minimum, maximum and step along each direction |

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
| `SQE_TOTAL_grid.dat` | Q point, then S(Q,E) at each energy |
| `SQE_grid_energy_axis.dat` | Energies (meV) |
| `SQE_COH_X-Y_grid.dat, SQE_INC_X_grid.dat` | Coherent and incoherent parts |

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-17-diffuse-scattering).
