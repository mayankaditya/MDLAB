# Phonon density of states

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
| `DOS.DAT` | Energy (meV), Na, P, S, total |
| `NWDOS` | The same, neutron-weighted |
| `DOSXYZ.DAT` | Resolved along x, y and z |
| `VACF.DAT` | Velocity autocorrelation |

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-1-phonon-density-of-states).
