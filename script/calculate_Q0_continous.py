import numpy as np


def calculate_Q0_continous(Nbr, xp, x, qhat, P, reset, test, cal, Nforget, sigm,
                           A, B, C, D, E, FmodA, FmodF, CalFac_Im, CalFac_Re, FileData,
                           Vfi, Vfq, Vci, Vcq, dt):
    Vfi = np.asarray(Vfi, dtype=float)
    Vfq = np.asarray(Vfq, dtype=float)
    Vci = np.asarray(Vci, dtype=float)
    FileData = np.asarray(FileData, dtype=float)
    niter = Vfi.shape[0]

    # data_out: one row per sample, [Vfi, Vfq, Vci, 0, 0, 0]
    data_out = np.zeros((niter, 6))
    data_out[:, 0] = Vfi
    data_out[:, 1] = Vfq
    data_out[:, 2] = Vci

    # data: same shape as the MATLAB version (Niter x 3), all zeros
    data = np.zeros((niter, 3))

    valid = 1.0

    return (Nbr,
            np.asarray(xp, dtype=float),
            np.asarray(x, dtype=float),
            np.asarray(qhat, dtype=float),
            np.asarray(P, dtype=float),
            valid,
            data_out,
            data)
