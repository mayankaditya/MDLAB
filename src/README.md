# MDLAB executable

**[MDLAB](MDLAB)** (40 MB) is the December 2026 release of MDLAB for 64-bit Linux. `README.txt` is a plain-text copy of these instructions and `THIRD_PARTY_NOTICES.txt` lists the software built into it.

It is a single ready-to-run program. All libraries (Intel MKL, HDF5, the Fortran and OpenMP runtimes) are built in, so nothing needs to be installed or compiled, and it runs on any Linux distribution with kernel 3.2 or newer (CentOS/RHEL 7 and later, Rocky, Ubuntu, Debian, SUSE, and most clusters).

| Works on | Does not work on |
| :--- | :--- |
| 64-bit Intel or AMD processors made after about 2009 | ARM processors (Apple Silicon, AWS Graviton, NVIDIA Grace, Raspberry Pi) |
| Windows 10 and 11 through WSL2 (see below) | Native macOS and native Windows |

## Install

```bash
mkdir -p ~/bin && cd ~/bin
wget https://github.com/mayankaditya/MDLAB/raw/main/src/MDLAB
chmod +x MDLAB
```

If you clone the repository, the program is already there, as `MDLAB/src/MDLAB`.

Optionally, check the download. This should print `OK`:

```bash
echo "2de7d3d07b685f735caacd66e984d873c3ade98333aad3995be387b9c3499450  MDLAB" | sha256sum -c
```

To call it as `MDLAB` from any folder, add it to your path (for example in `~/.bashrc`):

```bash
export PATH=$HOME/bin:$PATH
```

## Run the first example

```bash
git clone https://github.com/mayankaditya/MDLAB.git
cd MDLAB/Examples/01_DOS
export OMP_NUM_THREADS=4      # number of CPU cores to use
export OMP_STACKSIZE=512M
ulimit -s unlimited
MDLAB | tee mdlab.log
```

The run is complete when MDLAB prints `End of Code!`. Compare `NWDOS` with the file in the `reference` folder. Every feature has an example in [Examples](../Examples); the [user manual](../docs/USER_MANUAL.md) explains how to prepare your own calculation.

> **Running in parallel.** The ready-to-run executable uses OpenMP only. Start it directly as `MDLAB`, with `OMP_NUM_THREADS` set to the number of cores. Do not start it with `mpirun`: `mpirun -np 4` would run four identical copies of the same job. The `mpirun` commands in the feature guide are only for copies compiled from source with MPI.

**Input help.** After reading `INP_MDLAB`, MDLAB lists, for each switch that is on, the input files it needs, marked compulsory or optional, with an example of each. If a compulsory file is missing it stops before reading the trajectory.

## Windows (through WSL2)

The same program runs on Windows 10 (version 2004 or later) and Windows 11 under WSL2, Microsoft's built-in Linux.

1. Open PowerShell as administrator, run `wsl --install` and restart the computer. At its first start, Ubuntu asks for a user name and password.
2. Open **Ubuntu** from the Start menu and follow **Install** and **Run the first example** above (install git with `sudo apt install git`).

Tips:

- Keep trajectories and run folders in the Linux home folder (`~/...`), not under `/mnt/c`: reading large files from the Windows drive is many times slower.
- WSL2 gives Linux half of the computer's memory by default. For large trajectories, create `C:\Users\<you>\.wslconfig` with

  ```ini
  [wsl2]
  memory=48GB
  processors=16
  ```

  and run `wsl --shutdown` in PowerShell before opening Ubuntu again.
- Windows Explorer opens the Linux files at `\\wsl$\Ubuntu\home\<user>`.

## Problems

| Message | Meaning |
| :--- | :--- |
| `Permission denied` | Run `chmod +x MDLAB`. |
| `cannot execute binary file: Exec format error` | The computer has an ARM processor or is not Linux; see the table at the top. |
| `segmentation fault` | Run `ulimit -s unlimited` and `export OMP_STACKSIZE=512M` (larger for big systems), then try again. |

More in [Troubleshooting](../docs/USER_MANUAL.md#9-troubleshooting). Questions: [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com).

The third-party software built into MDLAB and its licences are listed in [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).
