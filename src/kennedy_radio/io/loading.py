import numpy as np


def load_npz(file_path):
    """
    Load experimental data and metadata from an NPZ file.

    Parameters
    ----------
    file_path : str or Path
        Path to the experimental data file.

    Returns
    -------
    data : numpy.ndarray
        Recorded signal samples.
    metadata : dict
        Experimental acquisition parameters.
    """

    with np.load(file_path, allow_pickle=False) as dataset:

        data = dataset["data"].copy()

        metadata = {}

        for key in dataset.files:

            if key != "data":

                value = dataset[key]

                if value.ndim == 0:
                    metadata[key] = value.item()
                else:
                    metadata[key] = value.copy()

    return data, metadata
