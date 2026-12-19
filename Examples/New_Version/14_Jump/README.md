# Jump analysis (experimental)

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `INP_JUMP` | Line 1: site cutoff (Å), number of sites, mobile element. Line 2: residence time (ps) |
| `CENTRE` | Reference sites, in fractional coordinates of the simulation cell |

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
| `Li-Cummulative-Hops-Sum-Li` | Jumps against time |
| `Li-Simultaneous-Jump-Statistics` | Jumps within the same time window |
| `Li-Waiting-Time-Histogram` | Waiting times |

> [!CAUTION]
> Experimental feature. No Na atom hops to a new site in this short trajectory, so all counts are zero. Use this folder as an input template.

The file names start with `Li` for every mobile element.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-14-jump-analysis-experimental).
