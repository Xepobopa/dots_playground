import numpy as np


def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-x))


"""
BCE algorithm
Arguments:
    p: probability from NN. Format (N, 1)
    y: right answers. Format (N, 1)
"""
def binary_cross_entropy(p: np.ndarray, y: np.ndarray) -> float:
    # algorithm uses log, so we need to remove 0 and 1 from inputs
    p = np.clip(p, 1e-7, 1 - 1e-7)
    errors = np.zeros((len(y), 1))
    for i, dot_color in enumerate(y):
        if dot_color[0] == 1:
            # orange
            errors[i] = [-np.log(p[i, 0])]
        else:
            # blue
            errors[i] = [-np.log(1 - p[i, 0])]
    return float(np.mean(errors))