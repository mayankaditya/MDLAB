# Diffraction

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames. Takes about a minute.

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
| `diffraction_powder.dat` | \|Q\| (Å⁻¹), intensity: unweighted, X-ray, neutron |
| `diffraction_hkl.dat` | Each reflection |

Set switch 3 to `2` for a faster pattern calculated from g(r), written to `diffraction_powder_debye.dat`.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-3-diffraction).
