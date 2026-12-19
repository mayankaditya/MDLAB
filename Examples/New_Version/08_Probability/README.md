# Atomic probability density

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `REF.vasp` | Unit cell |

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
| `PROB_X.vasp` | Density of each element, for VESTA |
| `PROBTOTAL.vasp` | Density of all atoms |

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-8-atomic-probability-density).
