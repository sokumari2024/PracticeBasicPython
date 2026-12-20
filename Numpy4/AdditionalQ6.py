import numpy as np


def move_last_section_first(data, num_splits):
    if data.ndim != 2:
        raise ValueError("data must be a 2D array.")
    if num_splits <= 0:
        raise ValueError("num_splits must be greater than zero.")
    if data.shape[0] % num_splits != 0:
        raise ValueError("The number of rows must divide evenly into num_splits.")

    sections = np.split(data, num_splits, axis=0)
    reordered_sections = [sections[-1], *sections[:-1]]
    return np.concatenate(reordered_sections, axis=0)


data = np.array(
    [
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90],
        [100, 110, 120],
    ]
)
num_splits = 2
modified_data = move_last_section_first(data, num_splits)
print(modified_data)