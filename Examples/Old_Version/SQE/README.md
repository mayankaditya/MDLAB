# Single-crystal S(Q,E)

Coherent and incoherent S(Q,E) along (H H 3) from a 64,000-atom SnTe simulation. The included trajectory has only the first frame, to show the format. A run needs your own full trajectory.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 2 0 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `KLISTMAN` | Q path, in units of the `PPOSCAR` reciprocal lattice |
| `PPOSCAR, SPOSCAR` | Primitive cell and supercell |
| `trajectory.lammpstrj` | First frame only |
| `SQETOTAL` | Result of the full calculation |
| `plot.py` | Plots the result |

## Run

With the full trajectory:

```bash
/path/to/MDLAB
python plot.py
```

To plot the included result, run only `python plot.py`.

## Output

| File | Content |
| :--- | :--- |
| `SQETOTAL` | Energy (meV), total, coherent, incoherent. One block for each of the 41 Q points |

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
