MDLAB, December 2026 release, for 64-bit Linux
==============================================

MDLAB calculates neutron scattering spectra, thermal and transport properties
from LAMMPS, VASP, GPUMD and DL-POLY trajectories.

MDLAB is one program file. It needs no other software:
all libraries are built into it.

Requirements
  - Linux on a 64-bit Intel or AMD processor (made after about 2009), any
    distribution with kernel 3.2 or newer; or Windows 10/11 through WSL2 (below).
    Not for ARM processors (Apple Silicon, Graviton) or native macOS.
  - Enough memory for your trajectory

Getting started
  1. Download the program and allow it to run:
         mkdir -p ~/bin && cd ~/bin
         wget https://github.com/mayankaditya/MDLAB/raw/main/src/MDLAB
         chmod +x MDLAB
         export PATH=$HOME/bin:$PATH     # add this line to ~/.bashrc to keep it
  2. Download the examples:
         git clone https://github.com/mayankaditya/MDLAB.git
  3. Run the first example:
         cd MDLAB/Examples/01_DOS
         export OMP_NUM_THREADS=4      # number of CPU cores to use
         export OMP_STACKSIZE=512M
         ulimit -s unlimited
         MDLAB | tee mdlab.log
     The run is complete when MDLAB prints "End of Code!".
     Compare NWDOS with the file in the "reference" folder.

Windows (through WSL2)
  This Linux program runs unchanged on Windows 10 (version 2004 or later) and
  Windows 11 under WSL2, Microsoft's built-in Linux subsystem.
  1. Open PowerShell as administrator and run
         wsl --install
     then restart the computer. Ubuntu is installed by default; at its first
     start it asks for a Linux user name and password.
  2. Open "Ubuntu" from the Start menu. Your Windows drives are under /mnt,
     e.g. C:\Users\you\Downloads is /mnt/c/Users/you/Downloads.
  3. Follow "Getting started" inside Ubuntu (for git: sudo apt install git).
  Tips
  - Keep trajectories and run folders in the Linux file system (~/...), not
    under /mnt/c: reading large files from /mnt/c is many times slower.
  - WSL2 gives Linux only part of the computer's memory by default (half of
    it). For large trajectories, create C:\Users\you\.wslconfig containing
         [wsl2]
         memory=48GB
         processors=16
     and run "wsl --shutdown" in PowerShell before opening Ubuntu again.
  - Results in ~ can be opened from Windows Explorer at \\wsl$\Ubuntu\home\<user>.
  - The Jupyter notebook also runs in WSL2:
         sudo apt install python3-venv
         python3 -m venv ~/venv && source ~/venv/bin/activate
         pip install jupyterlab numpy matplotlib h5py
         jupyter lab
     then open the link it prints in a Windows browser.

Input files
  Line 2 of INP_MDLAB has 20 switches. After reading INP_MDLAB, MDLAB prints,
  for every switch that is on, the files it needs:
    COMPULSORY  must be present
    OPTIONAL    defaults are used without it
    SETTING     a line of INP_MDLAB that the calculation uses
    SCREEN      a value typed (or piped with echo) at the start
  Each file is marked [found], [MISSING] or [EMPTY], and an example of every
  extra input file is shown. If a compulsory file is missing, MDLAB stops at
  once, before reading the trajectory. To run anyway, set
      export MDLAB_IGNORE_MISSING=1

  Switch 19 (1 or 2): phonopy FORCE_CONSTANTS from the MD displacements.
      Needs PPOSCAR and SPOSCAR (the phonopy unit cell and supercell) and,
      for value 2, the file INP_FC with a cutoff on line 4.
  Switch 20 (1): dynamic heterogeneity of mobile ions: non-Gaussian
      parameter, four-point susceptibility chi4, Fs(q,t) with a stretched-
      exponential fit. Optional file INP_DH.

Stopping and continuing QENS (switch 5 = 1) and powder S(|Q|,E) (5 = 4)
  MDLAB writes the file IQQQ after each Q bin and continues from it when run
  again (delete IQQQ to start from the first bin). Add a line
      STOP 10
  to IQQQ (or write a file IQQQ containing only that line) and the run ends
  after Q bin 10. To continue later, raise or remove the STOP line.
  The STOP line also works on a running job: MDLAB reads IQQQ again after
  every Q bin, e.g.   echo "STOP 10" >> IQQQ
  QENS has 19 bins (0.2-4.0 1/A), powder S(|Q|,E) has 200 (0-20 1/A).

Van Hove maps (switch 7 = 2)
  Only atom pairs closer than the end of the r grid (10 A) are checked, using
  a cell list when the box is at least 30 A wide (results are unchanged).
  The optional file INP_VANHOVE sets:
    line 1: time origins for the pair maps   (default 1; <= 0 = every stride frames, as before)
    line 2: time origins for the self maps   (default 0 = every stride frames)
    line 3: longest time in ps               (default 0 = half the run)
    line 4: lag step in frames               (default 1)

LAMMPS HDF5 trajectories
  MDLAB reads trajectories that LAMMPS writes in HDF5 (H5MD) format directly,
  without converting them. Positions and velocities go into one file, which
  must be named trajectory.h5:
      dump 1 all h5md 10 trajectory.h5 position velocity species box yes
  Write H5MD as the first word of line 1 of INP_MDLAB, for example: H5MD 1 1 1
  MDLAB reads only the frames and the data the chosen calculations need.

  To save space, dump only what you need:
    - Velocities only (density of states, SED, linewidths):
          dump 1 all h5md 10 trajectory.h5 velocity species
      LAMMPS stores no box in this case; MDLAB takes it from SPOSCAR.
    - Positions only (structure and diffusion; set line 1 to H5MD 0 1 1):
          dump 1 all h5md 10 trajectory.h5 position species box yes
  Notes:
    - Positions may be wrapped (the LAMMPS default) or unwrapped. MDLAB makes
      them continuous from frame to frame, so image flags are not needed. This
      requires that no atom moves more than half a box length between frames.
    - With both, write positions and velocities at the same interval.
    - LAMMPS writes HDF5 trajectories only for orthogonal boxes.

Parallel runs
  This program uses OpenMP only: it runs on one computer or node and uses as
  many cores as OMP_NUM_THREADS. Start it directly as MDLAB. Do not start it
  with mpirun: "mpirun -np 4" would run four identical copies of the same job.
  The mpirun commands in the online feature guide are only for copies compiled
  from source with MPI.

Documentation
  Website:       https://mayankaditya.github.io/MDLAB/
  User manual:   https://mayankaditya.github.io/MDLAB/manual.html
  Feature guide: https://mayankaditya.github.io/MDLAB/guide.html

Please cite
  M. K. Gupta, Computer Physics Communications 320, 109982 (2026).
  https://doi.org/10.1016/j.cpc.2025.109982

Contact
  mayankaditya@gmail.com

Third-party software built into MDLAB is listed in THIRD_PARTY_NOTICES.txt.
