# 3D pair distribution function

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |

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
| `GR3D_X-Y.txt` | 3D map for each pair |
| `GR3D_TOTAL.txt` | Total |

Line 15 sets a coarse grid of 41 points and 0.2 Å to keep the files small.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-16-3d-pair-distribution-function).
