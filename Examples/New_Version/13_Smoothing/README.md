# Trajectory smoothing (experimental)

Smooths the trajectory, then calculates the MSD from it. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `INP_DIFFUSIVE` | Mobile elements |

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
| `MSD` | MSD of the smoothed trajectory |

> [!CAUTION]
> Experimental feature. Elements in `INP_DIFFUSIVE` are averaged over 200 frames. All other atoms keep only motion below 2 meV. Compare the result with [`06_MSD`](../06_MSD).


The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-13-trajectory-smoothing-experimental).
