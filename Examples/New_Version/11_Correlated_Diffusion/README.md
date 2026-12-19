# Correlated diffusion (experimental)

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `INP_CORR` | Line 1: position of the mobile element in the element list. Line 2: relaxation time (ps). Line 3: hop length (Å). Line 4: cutoff (Å) |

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
| `NUMBER_OF_CORRELATEDIONS` | Number of ions hopping together, number of events |
| `JUMPLENGTH` | Jump lengths |

> [!CAUTION]
> Experimental feature. No Na atom hops to a new site in this short trajectory, so all counts are zero. Use this folder as an input template.


Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-11-correlated-diffusion-experimental).
