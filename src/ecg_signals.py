
import numpy as np
import wfdb


def load_ecg_segment(
    record_name="100",
    start_time=0,
    duration=10
):
    """
    Load a segment from the MIT-BIH
    Arrhythmia Database.

    Parameters
    ----------
    record_name : str
        PhysioNet record identifier.
    start_time : float
        Starting time in seconds.
    duration : float
        Segment duration in seconds.

    Returns
    -------
    time : numpy.ndarray
        Time values in seconds.
    signal : numpy.ndarray
        ECG amplitudes in mV.
    fs : float
        Sampling frequency in Hz.
    lead_name : str
        ECG channel name.
    """

    header = wfdb.rdheader(
        record_name,
        pn_dir="mitdb"
    )

    fs = header.fs

    start_sample = int(start_time * fs)
    end_sample = int((start_time + duration) * fs)

    if start_sample < 0 or end_sample > header.sig_len:
        raise ValueError("Requested segment is outside the recording.")

    record = wfdb.rdrecord(
        record_name,
        sampfrom=start_sample,
        sampto=end_sample,
        channels=[0],
        pn_dir="mitdb"
    )

    signal = record.p_signal[:, 0]

    time = (
        np.arange(start_sample, end_sample) / fs
    )

    lead_name = record.sig_name[0]

    return time, signal, fs, lead_name
