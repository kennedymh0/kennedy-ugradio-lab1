import numpy as np


def time_axis(nsamples, sample_rate):
    """
    Generate a uniformly sampled time axis.

    Parameters
    ----------
    nsamples : int
        Number of recorded samples.
    sample_rate : float
        Sampling rate in Hz.

    Returns
    -------
    numpy.ndarray
        Sample times in seconds.
    """
    return np.arange(nsamples) / sample_rate


def nyquist_rate(max_frequency):
    """
    Calculate the Nyquist rate in Hz for an input
    signal with a given maximum frequency in Hz.
    """
    return 2 * max_frequency


def nyquist_frequency(sample_rate):
    """
    Calculate the Nyquist frequency in Hz for
    a given sampling rate in Hz.
    """
    return sample_rate / 2


def alias_frequency(signal_freq, sample_rate):
    """
    Calculate the expected observed frequency
    of an ideally sampled real-valued signal.

    All input and output frequencies are in Hz.
    """
    return np.abs(
        signal_freq
        - sample_rate * np.round(signal_freq / sample_rate)
    )
