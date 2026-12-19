# Tetrahedral volumes

Volumes of the 54 PS<sub>4</sub> tetrahedra. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `TETRAINDEX` | One line for each tetrahedron: number, then its four S atoms |

## Run

```bash
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=512M
ulimit -s unlimited
echo "54 0" | mpirun -np 1 /path/to/TMDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `AVGTETRAVOL` | Volume (Å³), average distribution |
| `TETRAVOL` | Distribution for each tetrahedron |
| `AVGTETRAAREA, TETRAAREA` | Areas of the four faces |

`54 0` is the number of tetrahedra and octahedra, which the program asks for. The peak is at 4.4 Å³.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-9-polyhedral-volumes).
