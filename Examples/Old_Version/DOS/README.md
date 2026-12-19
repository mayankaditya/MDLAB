# Phonon density of states

Partial, total and neutron-weighted phonon density of states from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames.

**Switch on line 2 of `INP_MDLAB`:** `1 0 0 0 0 0 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `plot.py` | Plots the result |

## Run

```bash
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=1G
ulimit -s unlimited
echo 100 | /path/to/MDLAB
python plot.py
```

The number `100` is the maximum energy in meV, which MDLAB asks for.

## Output

| File | Content |
| :--- | :--- |
| `DOS.DAT` | Energy (meV), Na, P, S, total |
| `NWDOS` | The same, neutron-weighted |
| `DOSXYZ.DAT` | Resolved along x, y and z |
| `VACF.DAT` | Velocity auto-correlation function |

The `reference` folder holds the expected result.

Details: [user manual, section 5.1](../../../docs/USER_MANUAL.md#51-phonon-density-of-states).
