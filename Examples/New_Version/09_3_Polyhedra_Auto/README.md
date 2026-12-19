# Polyhedral volumes, automatic

Finds the S atoms around each P atom automatically. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `INP_POLYVOLAUTO` | Line 1: centre and ligand. Line 2: cutoff (Å). Line 3: number of nearest ligands (0 = all inside the cutoff), minimum number |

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
| `POLYVOLAUTO_AVG` | Mean volume, its fluctuation and coordination of each centre |
| `POLYVOLAUTO_TOTDIST` | Volume distribution |
| `POLYVOLAUTO_CN` | Coordination numbers |
| `POLYVOLAUTO_VS_T` | Mean volume against time |

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-9-polyhedral-volumes).
