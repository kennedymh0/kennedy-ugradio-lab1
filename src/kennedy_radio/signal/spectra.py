"""Functions for Fourier and spectral analysis."""

import numpy as np


def frequency_resolution(nsamples, sample_rate):
    """
    Calculate the frequency spacing between FFT bins in Hz.
    """
    return sample_rate / nsamples


def power_spectrum(data, sample_rate, remove_mean=True, *, remove_dc=None):
    """
    Calculate a normalized two-sided power spectrum.

    Parameters
    ----------
    data : numpy.ndarray
        One-dimensional real or complex signal.
    sample_rate : float
        Sampling rate in Hz.
    remove_mean : bool
        Whether to subtract the mean before the FFT.
    remove_dc : bool or None
        Alternative name for remove_mean.

    Returns
    -------
    frequencies : numpy.ndarray
        Frequency bins in Hz.
    power : numpy.ndarray
        Squared magnitude of the normalized FFT.
    """
    x = np.asarray(data)

    if x.ndim != 1:
        raise ValueError("Data must be one-dimensional.")

    if remove_dc is not None:
        remove_mean = remove_dc

    N = len(x)

    if remove_mean:
        x = x - np.mean(x)

    transform = np.fft.fft(x) / N
    frequencies = np.fft.fftfreq(N, d=1 / sample_rate)
    power = np.abs(transform)**2

    return (
        np.fft.fftshift(frequencies),
        np.fft.fftshift(power)
    )


def positive_power_spectrum(data, sample_rate, remove_mean=True, *, remove_dc=None):
    """
    Return the nonnegative-frequency portion of the
    power spectrum for a real-valued signal.

    Includes the Nyquist bin for even-length recordings.
    """
    x = np.asarray(data)

    if x.ndim != 1 or np.iscomplexobj(x):
        raise ValueError("Data must be a one-dimensional real signal.")

    if remove_dc is not None:
        remove_mean = remove_dc

    if remove_mean:
        x = x - np.mean(x)

    N = len(x)

    frequencies = np.fft.rfftfreq(N, d=1 / sample_rate)
    power = np.abs(np.fft.rfft(x) / N)**2

    return frequencies, power

def voltage_spectrum(data, sample_rate, remove_mean=True):
    """
    Calculate the normalized complex Fourier spectrum.

    Parameters
    ----------
    data : numpy.ndarray
        One-dimensional real or complex signal.
    sample_rate : float
        Sampling rate in Hz.
    remove_mean : bool
        Whether to remove the DC offset.

    Returns
    -------
    frequencies : numpy.ndarray
        Frequency bins in Hz.
    spectrum : numpy.ndarray
        Complex Fourier coefficients, retaining
        both amplitude and phase.
    """
    x = np.asarray(data)

    if x.ndim != 1 or x.size == 0:
        raise ValueError("Data must be a nonempty 1D array.")

    if remove_mean:
        x = x - np.mean(x)

    N = len(x)

    frequencies = np.fft.fftfreq(N, d=1 / sample_rate)
    spectrum = np.fft.fft(x) / N

    return (
        np.fft.fftshift(frequencies),
        np.fft.fftshift(spectrum)
    )


def extended_dft(data, sample_rate, frequencies,
                 remove_mean=True, chunk_size=128):
    """
    Evaluate the normalized DFT at specified frequencies.

    Parameters
    ----------
    data : numpy.ndarray
        One-dimensional real or complex signal.
    sample_rate : float
        Sampling rate in Hz.
    frequencies : numpy.ndarray
        Frequencies at which to evaluate the DFT, in Hz.
    remove_mean : bool
        Whether to remove the DC offset.
    chunk_size : int
        Number of frequencies evaluated at a time.

    Returns
    -------
    spectrum : numpy.ndarray
        Complex Fourier coefficients at the requested
        frequencies.
    """
    x = np.asarray(data)
    frequencies = np.asarray(frequencies, dtype=float)

    if x.ndim != 1 or x.size == 0:
        raise ValueError("Data must be a nonempty 1D array.")

    if frequencies.ndim != 1:
        raise ValueError("Frequencies must be one-dimensional.")

    if chunk_size < 1:
        raise ValueError("Chunk size must be positive.")

    if remove_mean:
        x = x - np.mean(x)

    N = len(x)
    t = np.arange(N) / sample_rate

    spectrum = np.empty(len(frequencies), dtype=complex)

    for start in range(0, len(frequencies), chunk_size):
        stop = min(start + chunk_size, len(frequencies))

        kernel = np.exp(
            -2j * np.pi * frequencies[start:stop, None] * t
        )

        spectrum[start:stop] = (kernel @ x) / N

    return spectrum
