# Diffuse scattering

(H H L) plane. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |
| `HKLPLANE` | Line 1: first direction, second direction, offset. Lines 2 and 3: minimum, maximum and step along each direction |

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
| `Neutron_Pairs.txt` | Q point, then the neutron-weighted intensity of each pair |
| `X_Ray_Pairs.txt` | The same, X-ray-weighted |
| `Unweighted_Pairs.txt` | The same, unweighted |

The step must fit the simulation cell: 1/3 for a 3×3×3 supercell. Q points in the output are in units of the simulation cell.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-17-diffuse-scattering).
