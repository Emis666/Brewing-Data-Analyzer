from typing import Any
import h5py
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
from numpy.typing import NDArray
import pandas as pd
from plotid.publish import publish
from plotid.tagplot import tagplot
import warnings


def read_metadata(file: str, path: str, attr_key: str) -> Any | None:
    try:
        with h5py.File(file, 'r') as hdf:
            group = hdf[path]
            return group.attrs[attr_key]
    except KeyError as e:
        warnings.warn(f"Metadata or path not found: {e}")
        return None


def read_data(file: str, path: str) -> NDArray | None:
    try:
        with h5py.File(file,'r') as hdf:
            if path in hdf:
                if isinstance(hdf[path], h5py.Dataset):
                    return hdf[path][()]
                else:
                    print(f"Warning: '{path}' in file '{file}' is a record, not a dataset.")
                    return None
            else:
                print(f"Warning: Path '{path}' not found in file '{file}'.")
                return None
    except(OSError, FileNotFoundError) as e:
        print(f"Error: Could not open the file '{file}'. Exceptions: {e}")
        return None


def check_equal_length(*arrays: NDArray) -> bool:
    if not arrays:     #if no arrays are passed at all, their lengths are considered as 0, so all of their lengths are equal
        return True  #in that case return True

    first_length=len(arrays[0])          #find the length of the first array passed
    for arr in arrays[1:]:       #loop through all of the arrays starting from the second
        if len(arr) != first_length: #if the length of any of the arrays is not equal to the length of the first array
            return False   #return False
    return True  #else return True



def process_time_data(data: NDArray) -> NDArray:
    pass


def remove_negatives(array: NDArray) -> NDArray:
    pass


def linear_interpolation(
    time: NDArray, start_time: float, end_time: float, start_y: float, end_y: float
) -> NDArray:
    pass


def interpolate_nan_data(time: NDArray, y_data: NDArray) -> NDArray:
    pass


def filter_data(data: NDArray, window_size: int) -> NDArray:
    """Filter data using a moving average approach.

    Args:
        data (NDArray): Data to be filtered
        window_size (int): Window size of the filter

    Returns:
        NDArray: Filtered data
    """
    output = []
    pad_width = window_size // 2
    padded_data = np.pad(array=data, pad_width=pad_width, mode="empty")
    for i in range(pad_width, padded_data.size - pad_width):
        # Implementieren Sie hier den SMA!
        sma = []
        output.append(sma)
    return np.array(output)



def calc_heater_heat_flux(P_heater: float, eta_heater: float) -> float:
    pass


def calc_convective_heat_flow(
    k_tank: float, area_tank: float, t_total: float, t_env: float
) -> float:
    pass


def calc_mass_flow(
    level_data: NDArray, tank_footprint: float, density: float
) -> NDArray:
    pass


def calc_transported_power(
    mass_flow: float, specific_heat_capacity: float, temperature: float
) -> float:
    pass


def store_plot_data(
    data: dict[str, NDArray], file_path: str, group_path: str, metadata: dict[str, Any]
) -> None:
    pass


def read_plot_data(
    file_path: str, group_path: str
) -> tuple[pd.DataFrame, dict[str, Any]]:
    pass


def plot_data(data: pd.DataFrame, formats: dict[str, str]) -> Figure:
    pass


def publish_plot(
    fig: Figure, source_paths: str | list[str], destination_path: str
) -> None:
    pass


if __name__ == "__main__":
    pass
