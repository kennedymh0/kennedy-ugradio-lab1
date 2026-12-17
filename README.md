# kennedy-radio

A Python package developed for ASTRON 121: Radio Astronomy Laboratory at the University of California, Berkeley.

**Author:** Kennedy Haynes

## Overview

This package contains reusable functions developed for Lab 1: Digitally Sampling a Sine Wave. These functions support the analysis of simulated signals and experimental voltage recordings acquired using a software-defined radio (SDR).

## Features

- Loading experimental NPZ data and metadata
- Time axes, Nyquist frequencies, and aliasing calculations
- Fourier transforms and power spectra
- Extended DFT calculations and spectral periodicity
- RMS voltage and crest factor calculations
- Noise power spectrum averaging and normalization
- Linear autocorrelation

## Installation

Install directly from GitHub:

```bash
python -m pip install git+https://github.com/kennedymh0/kennedy-ugradio-lab1.git
```

Alternatively, clone the repository and install locally:

```bash
git clone https://github.com/kennedymh0/kennedy-ugradio-lab1.git
cd kennedy-ugradio-lab1
python -m pip install -e .
```

## Usage

```python
import kennedy_radio
```

The package provides reusable numerical functions for the accompanying Lab 1 analysis and report notebooks.

## Dependencies

- Python 3.9 or later
- NumPy
- SciPy
- Matplotlib

## Validation

The package includes numerical tests comparing its implementations with analytical expectations and established Fourier relationships, including Parseval's theorem, spectral periodicity, aliasing, and autocorrelation.

All 13 numerical tests passed during local development.

## Experimental Data

The accompanying `data/` directory contains 65 experimental
NPZ files collected during Lab 1 by the Nyquil Stars group.

The recordings are organized into four subdirectories:

- `data/sinewave_test/`: Sinusoidal voltage recordings
- `data/nyquist/`: Nyquist sampling and aliasing measurements
- `data/noise_test/`: Noise voltage recordings
- `data/mixer/`: Heterodyne mixer measurements

The report uses relative file paths to access these recordings.
The original data directory structure must be preserved.

## Reproducing the Lab Report

The completed report is provided in
`Lab1_Kennedy_Haynes_Report.ipynb`.

To reproduce the analysis, obtain the complete submission
directory, navigate to it, and install the package and
additional notebook dependencies:

```bash
python -m pip install -e .
python -m pip install pandas jupyter ipykernel
```

Launch Jupyter Notebook from the same directory:

```bash
jupyter notebook
```

Open `Lab1_Kennedy_Haynes_Report.ipynb`, restart the
kernel, and run all cells sequentially.

All experimental data required by the notebook are included
in the submission. Figures are generated inline and saved
to a `figures/` directory created during execution.

No SDR hardware is required to reproduce the report analysis.

## Data Acquisition Scripts

The `scripts/acquisition/` directory contains original
collaborative data acquisition code developed by the
Nyquil Stars group during Spring 2026.

The scripts document the collection of sinusoidal signals,
noise recordings, and heterodyne mixer measurements using
the laboratory SDR hardware and the `ugradio` package.

These scripts are preserved for documentation, including
historical versions, and are not required to execute the
report notebook. Some historical versions may require
modifications to run with the final acquisition functions.

Original group repository:
https://github.com/kennedymh0/Astro-121-Radio-Stars

The `kennedy_radio` analysis package and accompanying report
were developed individually by Kennedy Haynes.