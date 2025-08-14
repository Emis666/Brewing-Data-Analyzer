import datetime
import os

import numpy as np

import project.functions as fn
import h5py


def main():

    file_path = "C:/Users/Emis/Desktop/Brewing-Data-Analyzer-main/pa-ws2425/project/data/data_GdD_Datensatz_WS2425 (1).h5" #declared path of the file
    #The explored hdf5 file indicated that there are 2 brewing processes: 'brewing_001' and 'brewing_002', as well as there are 3 tanks 'B001', 'B002', 'B004'
    brewing_id = 'brewing_0001' #brewing process, arbitrarily selected
    tank_id = 'B001'     #tank, arbitrarily selected
    measured_quantities = ('level', 'temperature', 'timestamp')   #quantities that are measured for each brewing process and each tank as indicated by the explored HDF5 file

    # d)
    brewing_path = f"{brewing_id}/"  # declaring a path for brewing process
    # reading the metadata of the brewing process using the read_metadata() declared in the functions.py
    T_env = fn.read_metadata(file_path, brewing_path, "T_env")
    specific_heat_capacity_beer = fn.read_metadata(file_path, brewing_path, "specific_heat_capacity_beer")
    density_beer = fn.read_metadata(file_path, brewing_path, "density_beer")
    # e)
    tank_path = f"{brewing_id}/{tank_id}"  # declaring a path for the tank
    # reading the metadata of the tank using the read_metadata() declared in the functions.py
    #These metadata are dependent on the tank as well as the brewing process. Generally, they are the same except for the power_heater attribute in tank B002 =0
    mass_tank = fn.read_metadata(file_path, tank_path, "mass_tank")
    surface_area_tank = fn.read_metadata(file_path, tank_path, "surface_area_tank")
    footprint_tank = fn.read_metadata(file_path, tank_path, "footprint_tank")
    heat_transfer_coeff_tank = fn.read_metadata(file_path, tank_path, "heat_transfer_coeff_tank")
    specific_heat_capacity_tank = fn.read_metadata(file_path, tank_path, "specific_heat_capacity_tank")
    power_heater = fn.read_metadata(file_path, tank_path, "power_heater")
    efficiency_heater = fn.read_metadata(file_path, tank_path, "efficiency_heater")

    # f)Declaration of an empty dictionary named df_data
    df_data = {}

    #2a declaring the dictionary
    raw_data={}
    #iterate over measured_quantities tuple so as to read data from read_data() using the path to .hdf5 file and path to data
    for quantity in measured_quantities:
        data_path=f"{brewing_id}/{tank_id}/{quantity}"  #declaring the path to data
        raw_data[quantity]=fn.read_data(file_path,data_path) #2d) using raw_data dictionary and quantity as a key to store raw data as Numpy arrays

#2e) Check if all the arrays have same dimensions
    if not fn.check_equal_length(*raw_data.values()):
       raise ValueError("Measured arrays have different lengths.") #if not raise ValueError




if __name__ == "__main__":
    main()


