# Snapshot in VASP format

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
echo "1 500" | mpirun -np 1 /path/to/TMDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `P00001.vasp, P00500.vasp` | Frames 1 and 500 as POSCAR files |

The program waits for two frame numbers. Enter `0` as the second number to write only one.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-12-snapshot-in-vasp-format).
