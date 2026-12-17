"""Numerical verification of kennedy_radio utilities."""

import numpy as np
from pathlib import Path
from tempfile import TemporaryDirectory

from kennedy_radio.io import load_npz

from kennedy_radio.signal import (
    time_axis,
    nyquist_rate,
    nyquist_frequency,
    alias_frequency,
    frequency_resolution,
    power_spectrum,
    positive_power_spectrum,
    voltage_spectrum,
    extended_dft,
    averaged_noise_psd,
    rms_voltage,
    crest_factor,
    autocorrelation
)


# Generate a synthetic sinusoidal signal
fs = 1_000_000
N = 1000
f0 = 200_000
A = 2.0

t = time_axis(N, fs)
x = A * np.cos(2 * np.pi * f0 * t)


# 1. Time axis
assert len(t) == N
assert np.allclose(np.diff(t), 1 / fs)

print("PASS: Time axis")


# 2. Nyquist calculations
assert nyquist_rate(f0) == 400_000
assert nyquist_frequency(fs) == 500_000

print("PASS: Nyquist calculations")


# 3. Aliasing
input_freqs = np.array([200e3, 800e3, 1200e3, 1800e3])

assert np.allclose(
    alias_frequency(input_freqs, fs),
    200e3
)

print("PASS: Alias frequencies")


# 4. Frequency resolution
assert frequency_resolution(N, fs) == 1000

print("PASS: Frequency resolution")


# 5. Two-sided power spectrum
f, P = power_spectrum(x, fs)

peak_indices = np.argsort(P)[-2:]

assert np.allclose(
    np.sort(f[peak_indices]),
    [-f0, f0]
)

assert np.allclose(P[peak_indices], A**2 / 4)

print("PASS: Two-sided power spectrum")


# 6. Positive-frequency power spectrum
f_pos, P_pos = positive_power_spectrum(x, fs)

assert np.isclose(f_pos[np.argmax(P_pos)], f0)
assert np.isclose(np.max(P_pos), A**2 / 4)
assert np.isclose(f_pos[-1], fs / 2)

print("PASS: Positive-frequency power spectrum")


# 7. Complex voltage spectrum and reconstruction
f_complex, X = voltage_spectrum(
    x, fs, remove_mean=False
)

x_reconstructed = np.fft.ifft(
    np.fft.ifftshift(X)
) * N

assert np.allclose(x, x_reconstructed)
assert np.isclose(
    np.sum(np.abs(X)**2),
    np.mean(x**2)
)

print("PASS: Fourier reconstruction and Parseval's theorem")


# 8. Extended DFT and spectral periodicity
test_freqs = np.array([-f0, f0])

X_original = extended_dft(x, fs, test_freqs)
X_shifted = extended_dft(x, fs, test_freqs + fs)

assert np.allclose(X_original, X_shifted)
assert np.allclose(np.abs(X_original)**2, A**2 / 4)

print("PASS: Extended DFT and spectral periodicity")


# 9. RMS voltage
assert np.isclose(rms_voltage(x), A / np.sqrt(2))

print("PASS: RMS voltage")


# 10. Crest factor
assert np.isclose(crest_factor(x), np.sqrt(2))

print("PASS: Crest factor")


# 11. Linear autocorrelation
lags, R_fft = autocorrelation(x, fs)

x_centered = x - np.mean(x)

R_direct = np.correlate(
    x_centered, x_centered, mode="full"
) / N

assert len(R_fft) == 2 * N - 1
assert np.allclose(R_fft, R_direct)
assert np.isclose(R_fft[N - 1], np.var(x))
assert np.isclose(lags[N - 1], 0)

print("PASS: Linear autocorrelation")


# 12. Averaged noise PSD
rng = np.random.default_rng(42)
noise = rng.normal(0, 1, size=(16, 1024))

f_noise, psd = averaged_noise_psd(noise, fs)

df = f_noise[1] - f_noise[0]

integrated_power = np.sum(psd) * df
expected_power = np.mean(np.var(noise, axis=1))

assert np.isclose(integrated_power, expected_power)

print("PASS: Averaged noise PSD normalization")


# 13. NPZ data loading
with TemporaryDirectory() as directory:

    filepath = Path(directory) / "test_data.npz"

    np.savez(
        filepath,
        data=x,
        sample_rate=fs,
        nsamples=N
    )

    loaded_data, metadata = load_npz(filepath)

    assert np.allclose(loaded_data, x)
    assert metadata["sample_rate"] == fs
    assert metadata["nsamples"] == N

print("PASS: NPZ data loading")


print("\nAll package tests passed successfully!")
