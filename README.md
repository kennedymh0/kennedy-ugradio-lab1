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

Experimental recordings and the lab report are maintained separately from this package. The report uses relative file paths to access the accompanying data directory.
