# Triplet area

Area of three S–S–S triangles. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `INP_TRIPLETS` | Line 1: number of triplets. Then three atom numbers on each line |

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
| `TRIPLET_AREA` | Area (Å²), one column for each triplet, average |

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-18-triplet-area).
