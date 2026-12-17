"""Voltage statistics and autocorrelation utilities."""

import numpy as np


def rms_voltage(data):
    """
    Calculate the root-mean-square voltage of a signal.

    Supports both real and complex signals.
    """
    x = np.asarray(data, dtype=complex)

    return np.sqrt(np.mean(np.abs(x)**2))


def crest_factor(data):
    """
    Calculate the ratio of peak absolute voltage
    to RMS voltage.
    """
    x = np.asarray(data, dtype=complex)

    rms = rms_voltage(x)

    if rms == 0:
        return np.nan

    return np.max(np.abs(x)) / rms


def autocorrelation(data, sample_rate, remove_mean=True):
    """
    Calculate linear autocorrelation using a zero-padded FFT.

    Parameters
    ----------
    data : numpy.ndarray
        One-dimensional real or complex signal.
    sample_rate : float
        Sampling rate in Hz.
    remove_mean : bool
        Whether to subtract the mean before correlation.

    Returns
    -------
    lags : numpy.ndarray
        Time lags in seconds.
    correlation : numpy.ndarray
        Linear autocorrelation using fixed-N normalization.
    """
    x = np.asarray(data)

    if x.ndim != 1 or x.size == 0:
        raise ValueError("Data must be a nonempty 1D array.")

    if remove_mean:
        x = x - np.mean(x)

    N = len(x)

    # FFT length sufficient to avoid circular overlap
    nfft = 2 * N

    transform = np.fft.fft(x, n=nfft)

    correlation = np.fft.ifft(
        np.abs(transform)**2
    ) / N

    # Arrange negative and positive lags
    correlation = np.concatenate(
        (correlation[nfft - N + 1:], correlation[:N])
    )

    lags = np.arange(-(N - 1), N) / sample_rate

    if not np.iscomplexobj(x):
        correlation = correlation.real

    return lags, correlation
