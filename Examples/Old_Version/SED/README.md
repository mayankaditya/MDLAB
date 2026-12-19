# Spectral energy density

Element-resolved spectral energy density along Γ–M–Γ–A from an 84,000-atom LiAlSiO<sub>4</sub> simulation. The velocity trajectory is too large to include, so a run needs your own.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 3 0 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `KLISTMAN` | Q path, in units of the `PPOSCAR` reciprocal lattice |
| `PPOSCAR, SPOSCAR` | Unit cell and 20×20×10 supercell |
| `SEDTOTAL` | Result of the full calculation |
| `plot.py` | Plots the result |

## Run

With your own `velocity.lammpstrj`:

```bash
/path/to/MDLAB
python plot.py
```

To plot the included result, run only `python plot.py`.

## Output

| File | Content |
| :--- | :--- |
| `SEDTOTAL` | Energy (meV), Li, O, Al, Si, total. One block for each of the 26 Q points |

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
