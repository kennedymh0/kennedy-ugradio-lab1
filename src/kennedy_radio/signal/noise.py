import numpy as np


def averaged_noise_psd(data, sample_rate):
    """
    Calculate an averaged one-sided power spectral
    density from multiple blocks of real-valued noise.

    Parameters
    ----------
    data : numpy.ndarray
        Two-dimensional array of noise samples.
        Shape: (nblocks, nsamples).
    sample_rate : float
        Sampling frequency in Hz.

    Returns
    -------
    frequencies : numpy.ndarray
        Positive frequency bins in Hz.
    psd : numpy.ndarray
        Averaged power spectral density in counts^2/Hz.
    """

    x = np.asarray(data, dtype=float)

    if x.ndim != 2:
        raise ValueError("Data must be two-dimensional.")

    nblocks, nsamples = x.shape

    # Remove the DC offset from each block
    x = x - np.mean(x, axis=1, keepdims=True)

    # Fourier transform of each block
    transform = np.fft.rfft(x, axis=1)

    # Calculate power spectral density
    psd_blocks = (
        np.abs(transform)**2 /
        (sample_rate * nsamples)
    )

    # Convert to one-sided PSD
    if nsamples % 2 == 0:
        psd_blocks[:, 1:-1] *= 2
    else:
        psd_blocks[:, 1:] *= 2

    # Average across all blocks
    psd = np.mean(psd_blocks, axis=0)

    frequencies = np.fft.rfftfreq(
        nsamples,
        d=1 / sample_rate
    )

    return frequencies, psd
