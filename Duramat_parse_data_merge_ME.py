from scipy.io import loadmat
from datetime import datetime

#### NOTES

# standardized files are here: \\nrel.gov\shared\Wind-data\Restricted\Projects\Duramat\Loads Analysis\data_FT_formatted
# standardize files binned by tracker angle here: \\nrel.gov\shared\Wind-data\Restricted\Projects\Duramat\Loads Analysis\data_filtered
# files that contain aggregated stats of all files: \\nrel.gov\shared\Wind-data\Restricted\Projects\Duramat\Loads Analysis\results

# dictionary contains a bunch of metadata, actual time series data can be found data[<variable name>]['processed']
# definition of variables can be found from the calibration and installation report here: \\nrel.gov\shared\Wind-data\Restricted\Projects\Duramat\Cal&InstallReport

#fpath = 'Y/Wind-data/Restricted/Projects/Duramat/Loads Analysis/results'
#stats_filt = loadmat('stats_filt.mat')
#stats_raw1min = loadmat('stats_raw1min.mat')
#stats_binfilt = loadmat('stats_binfilt.mat')

#import matlab.engine

# Start the MATLAB engine
#eng = matlab.engine.start_matlab()

# Call your .m file (assuming 'myMatlabFile.m' is in the MATLAB path or current directory)
#eng.myMatlabFile(nargout=0) # Use nargout=0 if the script doesn't return output arguments

# Stop the MATLAB engine
#eng.quit()

import h5py
import numpy as np

# Open the HDF5 file in read mode
with h5py.File('duramat_data.h5', 'r') as hf:
    # Access the dataset
    dataset = hf['Sonic_1_3DWindSpeed']

    # Extract all data as a NumPy array
    data_all = dataset[:]

    # Extract a specific slice of the data
    data_slice = dataset[10:20]

    # Extract data at a specific index
    data_index = dataset[5]

    time_index = hf['time_index']
    time_index = time_index[:]
    
    Sonic_1_3DWindSpeed = hf['Sonic_1_3DWindSpeed']
    Sonic_1_3DWindSpeed = Sonic_1_3DWindSpeed[:]
        
    Sonic_1_WindDirection = hf['Sonic_1_WindDirection']
    Sonic_1_WindDirection = Sonic_1_WindDirection[:]

    Sonic_1_Elevation = hf['Sonic_1_Elevation']
    Sonic_1_Elevation = Sonic_1_Elevation[:]

    Sonic_1_Temperature = hf['Sonic_1_Temperature']
    Sonic_1_Temperature = Sonic_1_Temperature[:]
    
    Tracker_angle_drive = hf['Tracker_angle_drive']
    Tracker_angle_drive = Tracker_angle_drive[:]

    Pier_bending = hf['Pier_bending']
    Pier_bending = Pier_bending[:]
    
    Q_Drive_North = hf['Q_Drive_North']
    Q_Drive_North = Q_Drive_North[:]

    Q_Drive_South = hf['Q_Drive_South']
    Q_Drive_South = Q_Drive_South[:]

    Q_South_End = hf['Q_South_End']
    Q_South_End = Q_South_End[:]
    
    Panel_defl_mid = hf['Panel_defl_mid']
    Panel_defl_mid = Panel_defl_mid[:]

    Panel_defl_quart = hf['Panel_defl_quart']
    Panel_defl_quart = Panel_defl_quart[:]
    
    AccNW_X = hf['AccNW_X']
    AccNW_X = AccNW_X[:]

    AccNW_Y = hf['AccNW_Y']
    AccNW_Y = AccNW_Y[:]

    AccNE_X = hf['AccNE_X']
    AccNE_X = AccNE_X[:]

    AccNE_Y = hf['AccNE_Y']
    AccNE_Y = AccNE_Y[:]
    
import pandas as pd
import numpy as np
from datetime import datetime

# Reshape into 1-D vectors        
time_index_series = pd.Series(time_index)
time_series = time_index_series.str.decode("utf-8")
time_index_datetime = pd.to_datetime(time_series)
time_index_datetime_array = time_index_datetime.to_numpy()
time_index_datetime_vector = time_index_datetime_array.reshape(1, -1)
Sonic_1_3DWindSpeed_vector = Sonic_1_3DWindSpeed.reshape(1, -1)
Sonic_1_WindDirection_vector = Sonic_1_WindDirection.reshape(1, -1)
Sonic_1_Elevation_vector = Sonic_1_Elevation.reshape(1, -1)
Sonic_1_Temperature_vector = Sonic_1_Temperature.reshape(1, -1)
Tracker_angle_drive_vector = Tracker_angle_drive.reshape(1, -1)
Pier_bending_vector = Pier_bending.reshape(1, -1)
Q_Drive_North_vector = Q_Drive_North.reshape(1, -1)
Q_Drive_South_vector = Q_Drive_South.reshape(1, -1)
Q_South_End_vector = Q_South_End.reshape(1, -1)
Panel_defl_mid_vector = Panel_defl_mid.reshape(1, -1)
Panel_defl_quart_vector = Panel_defl_quart.reshape(1, -1)
AccNW_X_vector = AccNW_X.reshape(1, -1)
AccNW_Y_vector = AccNW_Y.reshape(1, -1)
AccNE_X_vector = AccNE_X.reshape(1, -1)
AccNE_Y_vector = AccNE_Y.reshape(1, -1)


import numpy as np

def wind_components(speed, elevation, direction):
    """
    Converts wind speed, elevation, and direction to u, v, w components.

    Args:
        speed (float or array-like): Wind speed in m/s.
        elevation (float or array-like): Elevation angle in degrees.
        direction (float or array-like): Wind direction in degrees (meteorological convention, 
                                         where 0/360 is North, 90 is East, 180 is South, and 270 is West).

    Returns:
        tuple: A tuple containing u, v, and w components as numpy arrays.
               u: Eastward wind component (m/s)
               v: Northward wind component (m/s)
               w: Vertical wind component (m/s)
    """

    rad_elevation = np.radians(elevation)
    rad_direction = np.radians(direction)

    # Calculate u, v, w components
    u = speed * np.cos(rad_elevation) * np.sin(rad_direction)
    v = speed * np.cos(rad_elevation) * np.cos(rad_direction)
    w = speed * np.sin(rad_elevation)

    return u, v, w

Sonic_1_u_vector, Sonic_1_v_vector, Sonic_1_w_vector = wind_components(Sonic_1_3DWindSpeed_vector, Sonic_1_Elevation_vector, Sonic_1_WindDirection_vector)

Sonic_1_u, Sonic_1_v, Sonic_1_w = wind_components(Sonic_1_3DWindSpeed, Sonic_1_Elevation, Sonic_1_WindDirection)

Sonic_1_Umag = (Sonic_1_u**2+Sonic_1_v**2)**0.5
Sonic_1_Umag_vector = (Sonic_1_u_vector**2+Sonic_1_v_vector**2)**0.5

# Sweeps for wind directions from west, north-west, north and east
index_west = np.where((Sonic_1_WindDirection > 260) & (Sonic_1_WindDirection < 280))[1]
time_index_west = time_index[index_west]
Sonic_1_3DWindSpeed_west = Sonic_1_3DWindSpeed[(Sonic_1_WindDirection > 260) & (Sonic_1_WindDirection < 280)]
Tracker_angle_drive_west = Tracker_angle_drive[(Sonic_1_WindDirection > 260) & (Sonic_1_WindDirection < 280)]

index_northwest = np.where((Sonic_1_WindDirection > 295) & (Sonic_1_WindDirection < 315))[1]
Sonic_1_3DWindSpeed_northwest = Sonic_1_3DWindSpeed[(Sonic_1_WindDirection > 295) & (Sonic_1_WindDirection < 315)]
Tracker_angle_drive_northwest = Tracker_angle_drive[(Sonic_1_WindDirection > 295) & (Sonic_1_WindDirection < 315)]

index_north = np.where((Sonic_1_WindDirection > 350) | (Sonic_1_WindDirection < 10))[1]
Sonic_1_3DWindSpeed_north = Sonic_1_3DWindSpeed[(Sonic_1_WindDirection > 350) | (Sonic_1_WindDirection < 10)]
Tracker_angle_drive_north = Tracker_angle_drive[(Sonic_1_WindDirection > 350) | (Sonic_1_WindDirection < 10)]

index_east = np.where((Sonic_1_WindDirection > 70) & (Sonic_1_WindDirection < 110))[1]
Sonic_1_3DWindSpeed_east = Sonic_1_3DWindSpeed[(Sonic_1_WindDirection > 70) & (Sonic_1_WindDirection < 110)]
Tracker_angle_drive_east = Tracker_angle_drive[(Sonic_1_WindDirection > 70) & (Sonic_1_WindDirection < 110)]


import matplotlib.pyplot as plt

plt.figure()
plt.plot(Sonic_1_3DWindSpeed_west,label='west')
plt.plot(Sonic_1_3DWindSpeed_northwest,label='northwest')
plt.plot(Sonic_1_3DWindSpeed_north,label='north')
plt.plot(Sonic_1_3DWindSpeed_east,label='east')
plt.ylabel('Wind speed (m/s)')
plt.title('DuraMAT')
#plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.plot(Tracker_angle_drive_west,label='west')
plt.plot(Tracker_angle_drive_northwest,label='northwest')
plt.plot(Tracker_angle_drive_north,label='north')
plt.plot(Tracker_angle_drive_east,label='east')
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
#plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='lower right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Sonic_1_3DWindSpeed_west, bins=np.arange(0, 20, 1), edgecolor='none',density=True,alpha=0.3,label='west')
plt.hist(Sonic_1_3DWindSpeed_northwest, bins=np.arange(0, 20, 1), edgecolor='none',density=True,alpha=0.3,label='northwest')
plt.hist(Sonic_1_3DWindSpeed_north, bins=np.arange(0, 20, 1), edgecolor='none',density=True,alpha=0.3,label='north')
plt.hist(Sonic_1_3DWindSpeed_east, bins=np.arange(0, 20, 1), edgecolor='none',density=True,alpha=0.3,label='east')
plt.xlabel('Wind speed (m/s)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Tracker_angle_drive_west, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='west')
plt.hist(Tracker_angle_drive_northwest, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='northwest')
plt.hist(Tracker_angle_drive_north, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='north')
plt.hist(Tracker_angle_drive_east, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='east')
plt.xlabel('Tracker angle drive (deg)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.scatter(np.arange(0, len(Tracker_angle_drive_west)),Tracker_angle_drive_west,c=Sonic_1_3DWindSpeed_west, cmap='viridis',s=4, marker='o',label='west')
#plt.ylim(-10, 10)    
plt.xlabel("Time")
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
plt.tight_layout()
plt.legend(loc='upper left',fontsize=10)
plt.colorbar(label='Wind speed (m/s)')

plt.figure()
plt.scatter(np.arange(0, len(Tracker_angle_drive_northwest)),Tracker_angle_drive_northwest,c=Sonic_1_3DWindSpeed_northwest, cmap='viridis',s=4, marker='o',label='northwest')
#plt.ylim(-10, 10)    
plt.xlabel("Time")
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
plt.tight_layout()
plt.legend(loc='upper left',fontsize=10)
plt.colorbar(label='Wind speed (m/s)')

plt.figure()
plt.scatter(np.arange(0, len(Tracker_angle_drive_east)),Tracker_angle_drive_east,c=Sonic_1_3DWindSpeed_east, cmap='viridis',s=4, marker='o',label='east')
#plt.ylim(-10, 10)    
plt.xlabel("Time")
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
plt.tight_layout()
plt.legend(loc='upper left',fontsize=10)
plt.colorbar(label='Wind speed (m/s)')

# Tracker angles at wind speeds > 10 m/s

index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_west_U10 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10)]
index_west_U15 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 15))[1]
Tracker_angle_drive_west_U15 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 15)]
index_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]

index_northwest_U10 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_northwest_U10 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 10)]
index_northwest_U15 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 15))[1]
Tracker_angle_drive_northwest_U15 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 15)]
index_northwest_U20 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]

index_north_U5 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 5))[1]
Tracker_angle_drive_north_U5 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 5)]
index_north_U10 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]
index_north_U15 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 15))[1]
Tracker_angle_drive_north_U15 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 15)]

index_east_U10 = np.where((Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_east_U10 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10)]
index_east_U15 = np.where((Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 15))[1]
Tracker_angle_drive_east_U15 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 15)]
index_east_U20 = np.where((Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_east_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 20)]


plt.figure()
#plt.plot(Tracker_angle_drive_west_U10,label='west U10')
#plt.plot(Tracker_angle_drive_west_U15,label='west U15')
plt.plot(Tracker_angle_drive_east_U20,label='east U20')
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
#plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='lower right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Tracker_angle_drive_west_U10, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='west U10')
plt.hist(Tracker_angle_drive_west_U15, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='west U15')
plt.hist(Tracker_angle_drive_west_U20, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='west U20')
plt.xlabel('Tracker angle drive (deg)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
#plt.plot(Tracker_angle_drive_northwest_U10,label='northwest U10')
#plt.plot(Tracker_angle_drive_northwest_U15,label='northwest U15')
plt.plot(Tracker_angle_drive_northwest_U20,label='northwest U20')
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
#plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='lower right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Tracker_angle_drive_northwest_U10, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='northwest U10')
plt.hist(Tracker_angle_drive_northwest_U15, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='northwest U15')
plt.hist(Tracker_angle_drive_northwest_U20, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='northwest U20')
plt.xlabel('Tracker angle drive (deg)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50])
plt.legend(loc='upper center',fontsize=10)
plt.show()

plt.figure()
plt.hist(Tracker_angle_drive_north_U5, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='north U5')
plt.hist(Tracker_angle_drive_north_U10, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='north U10')
plt.hist(Tracker_angle_drive_north_U15, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='north U15')
plt.xlabel('Tracker angle drive (deg)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50])
plt.legend(loc='upper center',fontsize=10)
plt.show()

plt.figure()
#plt.plot(Tracker_angle_drive_east_U10,label='east U10')
#plt.plot(Tracker_angle_drive_east_U15,label='east U15')
plt.plot(Tracker_angle_drive_east_U20,label='east U20')
plt.ylabel('Tracker angle drive (deg)')
plt.title('DuraMAT')
#plt.xticks([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
plt.legend(loc='lower right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Tracker_angle_drive_east_U10, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='east U10')
plt.hist(Tracker_angle_drive_east_U15, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='east U15')
plt.hist(Tracker_angle_drive_east_U20, bins=np.arange(-50, 50, 5), edgecolor='none',density=True,alpha=0.3,label='east U20')
plt.xlabel('Tracker angle drive (deg)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,50])
plt.legend(loc='upper right',fontsize=10)
plt.show()


# Reference values (Bao et al. 2025)

Tilt_angle_force_Bao = [-60, -45, -30, -15, 0]
CFx_mean_Bao = [1.69, 1.10, 0.87, 0.33, 0]
CFx_peak_Bao = [1.87, 1.20, 0.93, 0.33, 0]
CFz_mean_Bao = [-0.90, -0.95, -1.21, -0.61, -0.21]
CFz_peak_Bao = [-0.98, -1.04, -1.32, -0.65, -0.22]

Tilt_angle_moment_Bao = [-60, -45, -30, -15, 0, 15, 30, 45, 60]
Ctorque_mean_Bao = [-0.14, -0.14, -0.17, -0.12, -0.09, -0.17, -0.22, -0.19, -0.19]
Ctorque_peak_Bao = [-0.15, -0.15, -0.18, -0.13, -0.10, -0.19, -0.23, -0.21, -0.20]

# Turbulent inflow 10-min period (40 deg)

index_10min_40_west_turbulent_inflow = 139
time_series_start_10min_40_west_turbulent_inflow = time_index_datetime[index_10min_40_west_turbulent_inflow]
time_series_10min_40_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_40_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)
Sonic_1_u_10min_40_west_turbulent_inflow = Sonic_1_u[index_10min_40_west_turbulent_inflow,:]
Sonic_1_v_10min_40_west_turbulent_inflow = Sonic_1_v[index_10min_40_west_turbulent_inflow,:]
Sonic_1_w_10min_40_west_turbulent_inflow = Sonic_1_w[index_10min_40_west_turbulent_inflow,:]
Sonic_1_t_10min_40_west_turbulent_inflow = Sonic_1_Temperature[index_10min_40_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_40_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_40_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_40_west_turbulent_inflow,:]

Q_Drive_North_10min_40_west_turbulent_inflow = Q_Drive_North[index_10min_40_west_turbulent_inflow,:]
Panel_defl_mid_10min_40_west_turbulent_inflow = Panel_defl_mid[index_10min_40_west_turbulent_inflow,:]
AccNW_X_10min_40_west_turbulent_inflow = AccNW_X[index_10min_40_west_turbulent_inflow,:]
AccNW_Y_10min_40_west_turbulent_inflow = AccNW_Y[index_10min_40_west_turbulent_inflow,:]
AccNE_X_10min_40_west_turbulent_inflow = AccNE_X[index_10min_40_west_turbulent_inflow,:]
AccNE_Y_10min_40_west_turbulent_inflow = AccNE_Y[index_10min_40_west_turbulent_inflow,:]
Pier_bending_moment_10min_40_west_turbulent_inflow = Pier_bending[index_10min_40_west_turbulent_inflow,:]

#Drag_force_10min_40_west_turbulent_inflow = Drag_force[index_10min_40_west_turbulent_inflow,:]
#Lift_force_10min_40_west_turbulent_inflow = Lift_force[index_10min_40_west_turbulent_inflow,:]
Drag_force_10min_40_west_turbulent_inflow = -1*Q_Drive_North_10min_40_west_turbulent_inflow*np.sin(np.radians(40))/(0.1*4.12)
Lift_force_10min_40_west_turbulent_inflow = -1*Q_Drive_North_10min_40_west_turbulent_inflow*np.cos(np.radians(40))/(0.1*4.12)

Tracker_angle_drive_10min_40_west_turbulent_inflow = Tracker_angle_drive[index_10min_40_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_40_west_turbulent_inflow = -1*Q_Drive_North[index_10min_40_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_40_west_turbulent_inflow)))/(0.1*4.12)
Lift_force_tracker_angle_10min_40_west_turbulent_inflow = -1*Q_Drive_North[index_10min_40_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_40_west_turbulent_inflow)))/(0.1*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow = (Drag_force_tracker_angle_10min_40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow = (Lift_force_tracker_angle_10min_40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow = (Q_Drive_North_10min_40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow = (Pier_bending_moment_10min_40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow**2*0.5*A_north*4.12)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[7]), color='red', linestyle='--', linewidth=1.5,label='Mean 45° (Bao 2025)')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,3]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_40_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_40_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_40_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_40_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_40_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_40_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_40_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_40_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_40_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_40_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_40_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_40_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_40_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_40_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_40_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_40_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_40_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_40_west_turbulent_inflow,    
    }

DuraMAT_tilt40deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt40deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt40deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_40_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_40_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_40_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_40_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_40_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_40_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_40_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_40_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_40_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_40_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()


Windspeed_neg40_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5))[1]

# Turbulent inflow 10-min period (-40 deg)

index_10min_neg40_west_turbulent_inflow = 2601
time_series_start_10min_neg40_west_turbulent_inflow = time_index_datetime[index_10min_neg40_west_turbulent_inflow]
time_series_10min_neg40_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_neg40_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)
Sonic_1_u_10min_neg40_west_turbulent_inflow = Sonic_1_u[index_10min_neg40_west_turbulent_inflow,:]
Sonic_1_v_10min_neg40_west_turbulent_inflow = Sonic_1_v[index_10min_neg40_west_turbulent_inflow,:]
Sonic_1_w_10min_neg40_west_turbulent_inflow = Sonic_1_w[index_10min_neg40_west_turbulent_inflow,:]
Sonic_1_t_10min_neg40_west_turbulent_inflow = Sonic_1_Temperature[index_10min_neg40_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_neg40_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_neg40_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_neg40_west_turbulent_inflow,:]
Tracker_angle_drive_10min_neg40_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg40_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_neg40_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_neg40_west_turbulent_inflow)

Q_Drive_North_10min_neg40_west_turbulent_inflow = Q_Drive_North[index_10min_neg40_west_turbulent_inflow,:]
Panel_defl_mid_10min_neg40_west_turbulent_inflow = Panel_defl_mid[index_10min_neg40_west_turbulent_inflow,:]
AccNW_X_10min_neg40_west_turbulent_inflow = AccNW_X[index_10min_neg40_west_turbulent_inflow,:]
AccNW_Y_10min_neg40_west_turbulent_inflow = AccNW_Y[index_10min_neg40_west_turbulent_inflow,:]
AccNE_X_10min_neg40_west_turbulent_inflow = AccNE_X[index_10min_neg40_west_turbulent_inflow,:]
AccNE_Y_10min_neg40_west_turbulent_inflow = AccNE_Y[index_10min_neg40_west_turbulent_inflow,:]
Pier_bending_moment_10min_neg40_west_turbulent_inflow = Pier_bending[index_10min_neg40_west_turbulent_inflow,:]

Drag_force_10min_neg40_west_turbulent_inflow = Q_Drive_North_10min_neg40_west_turbulent_inflow*np.sin(np.radians(40))/(0.1*4.12)
Lift_force_10min_neg40_west_turbulent_inflow = -1*Q_Drive_North_10min_neg40_west_turbulent_inflow*np.cos(np.radians(40))/(0.1*4.12)
Tracker_angle_drive_10min_neg40_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg40_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_neg40_west_turbulent_inflow = Q_Drive_North[index_10min_neg40_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg40_west_turbulent_inflow)))/(0.1*4.12)
Lift_force_tracker_angle_10min_neg40_west_turbulent_inflow = -1*Q_Drive_North[index_10min_neg40_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg40_west_turbulent_inflow)))/(0.1*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow = (Drag_force_tracker_angle_10min_neg40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow = (Lift_force_tracker_angle_10min_neg40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow = (Q_Drive_North_10min_neg40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow = (Pier_bending_moment_10min_neg40_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow**2*0.5*A_north*4.12)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFx_mean_Bao[1]), color='red', linestyle='--', linewidth=1.5,label='Mean -45° (Bao 2025)')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFz_mean_Bao[1]), color='red', linestyle='--', linewidth=1.5,label='Mean -45° (Bao 2025)')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[1]), color='red', linestyle='--', linewidth=1.5,label='Mean -45° (Bao 2025)')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -40°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.5]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()



# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg40_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_neg40_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_neg40_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_neg40_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_neg40_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_neg40_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_neg40_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_neg40_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_neg40_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_neg40_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_neg40_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_neg40_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_neg40_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_neg40_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_neg40_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_neg40_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_neg40_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_neg40_west_turbulent_inflow,
}

DuraMAT_tilt40deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt40deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tiltneg40deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_neg40_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_neg40_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_neg40_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_neg40_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_neg40_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_neg40_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_neg40_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_neg40_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_neg40_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_neg40_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()


Windspeed_neg20_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -17.5) & (Tracker_angle_drive_vector > -22.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -17.5) & (Tracker_angle_drive_vector > -22.5))[1]

# Turbulent inflow 10-min period (-20 deg)

index_10min_neg20_west_turbulent_inflow = 3921
#index_10min_neg20_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_neg20_west_turbulent_inflow = time_index_datetime[index_10min_neg20_west_turbulent_inflow]
time_series_10min_neg20_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_neg20_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)
Sonic_1_u_10min_neg20_west_turbulent_inflow = Sonic_1_u[index_10min_neg20_west_turbulent_inflow,:]
Sonic_1_v_10min_neg20_west_turbulent_inflow = Sonic_1_v[index_10min_neg20_west_turbulent_inflow,:]
Sonic_1_w_10min_neg20_west_turbulent_inflow = Sonic_1_w[index_10min_neg20_west_turbulent_inflow,:]
Sonic_1_t_10min_neg20_west_turbulent_inflow = Sonic_1_Temperature[index_10min_neg20_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_neg20_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_neg20_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_neg20_west_turbulent_inflow,:]
Tracker_angle_drive_10min_neg20_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg20_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_neg20_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_neg20_west_turbulent_inflow)

Q_Drive_North_10min_neg20_west_turbulent_inflow = Q_Drive_North[index_10min_neg20_west_turbulent_inflow,:]
Panel_defl_mid_10min_neg20_west_turbulent_inflow = Panel_defl_mid[index_10min_neg20_west_turbulent_inflow,:]
AccNW_X_10min_neg20_west_turbulent_inflow = AccNW_X[index_10min_neg20_west_turbulent_inflow,:]
AccNW_Y_10min_neg20_west_turbulent_inflow = AccNW_Y[index_10min_neg20_west_turbulent_inflow,:]
AccNE_X_10min_neg20_west_turbulent_inflow = AccNE_X[index_10min_neg20_west_turbulent_inflow,:]
AccNE_Y_10min_neg20_west_turbulent_inflow = AccNE_Y[index_10min_neg20_west_turbulent_inflow,:]

Drag_force_10min_neg20_west_turbulent_inflow = Q_Drive_North_10min_neg20_west_turbulent_inflow*np.sin(np.radians(20))/(0.15*4.12)
Lift_force_10min_neg20_west_turbulent_inflow = -1*Q_Drive_North_10min_neg20_west_turbulent_inflow*np.cos(np.radians(20))/(0.15*4.12)

Tracker_angle_drive_10min_neg20_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg20_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_neg20_west_turbulent_inflow = Q_Drive_North[index_10min_neg20_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg20_west_turbulent_inflow)))/(0.15*4.12)
Lift_force_tracker_angle_10min_neg20_west_turbulent_inflow = -1*Q_Drive_North[index_10min_neg20_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg20_west_turbulent_inflow)))/(0.15*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow = (Drag_force_tracker_angle_10min_neg20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow = (Lift_force_tracker_angle_10min_neg20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow = (Q_Drive_North_10min_neg20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow**2*A_north*4.12)

Pier_bending_moment_10min_neg20_west_turbulent_inflow = Pier_bending[index_10min_neg20_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow = (Pier_bending_moment_10min_neg20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow**2*0.5*A_north*4.12)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFx_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
plt.axvline(x=0.48, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFz_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
plt.axvline(x=1.03, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
plt.axvline(x=0.126, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,1.2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()



# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg20_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_neg20_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_neg20_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_neg20_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_neg20_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_neg20_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_neg20_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_neg20_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_neg20_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_neg20_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_neg20_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_neg20_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_neg20_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_neg20_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_neg20_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_neg20_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_neg20_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_neg20_west_turbulent_inflow,
}

DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tiltneg20deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_neg20_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_neg20_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_neg20_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_neg20_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_neg20_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_neg20_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_neg20_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_neg20_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_neg20_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_neg20_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()





Windspeed_neg10_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5))[1]

# Turbulent inflow 10-min period (-10 deg)

index_10min_neg10_west_turbulent_inflow = 11830
time_series_start_10min_neg10_west_turbulent_inflow = time_index_datetime[index_10min_neg10_west_turbulent_inflow]
time_series_10min_neg10_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_neg10_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_neg10_west_turbulent_inflow = Sonic_1_u[index_10min_neg10_west_turbulent_inflow,:]
Sonic_1_v_10min_neg10_west_turbulent_inflow = Sonic_1_v[index_10min_neg10_west_turbulent_inflow,:]
Sonic_1_w_10min_neg10_west_turbulent_inflow = Sonic_1_w[index_10min_neg10_west_turbulent_inflow,:]
Sonic_1_t_10min_neg10_west_turbulent_inflow = Sonic_1_Temperature[index_10min_neg10_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_neg10_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_neg10_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_neg10_west_turbulent_inflow,:]
Tracker_angle_drive_10min_neg10_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg10_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_neg10_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_neg10_west_turbulent_inflow)

Q_Drive_North_10min_neg10_west_turbulent_inflow = Q_Drive_North[index_10min_neg10_west_turbulent_inflow,:]
Panel_defl_mid_10min_neg10_west_turbulent_inflow = Panel_defl_mid[index_10min_neg10_west_turbulent_inflow,:]
AccNW_X_10min_neg10_west_turbulent_inflow = AccNW_X[index_10min_neg10_west_turbulent_inflow,:]
AccNW_Y_10min_neg10_west_turbulent_inflow = AccNW_Y[index_10min_neg10_west_turbulent_inflow,:]
AccNE_X_10min_neg10_west_turbulent_inflow = AccNE_X[index_10min_neg10_west_turbulent_inflow,:]
AccNE_Y_10min_neg10_west_turbulent_inflow = AccNE_Y[index_10min_neg10_west_turbulent_inflow,:]
Drag_force_10min_neg10_west_turbulent_inflow = Q_Drive_North_10min_neg10_west_turbulent_inflow*np.sin(np.radians(10))/(0.2*4.12)
Lift_force_10min_neg10_west_turbulent_inflow = -1*Q_Drive_North_10min_neg10_west_turbulent_inflow*np.cos(np.radians(10))/(0.2*4.12)

Tracker_angle_drive_10min_neg10_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg10_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_neg10_west_turbulent_inflow = Q_Drive_North[index_10min_neg10_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg10_west_turbulent_inflow)))/(0.2*4.12)
Lift_force_tracker_angle_10min_neg10_west_turbulent_inflow = -1*Q_Drive_North[index_10min_neg10_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg10_west_turbulent_inflow)))/(0.2*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow = (Drag_force_tracker_angle_10min_neg10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow = (Lift_force_tracker_angle_10min_neg10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow = (Q_Drive_North_10min_neg10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow**2*A_north*4.12)

Pier_bending_moment_10min_neg10_west_turbulent_inflow = Pier_bending[index_10min_neg10_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow = (Pier_bending_moment_10min_neg10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow**2*0.5*A_north*4.12)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFx_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.02]) 
plt.xticks([0,0.005,0.01,0.015,0.02]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFz_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,1]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[3]), color='red', linestyle='--', linewidth=1.5,label='Mean -15° (Bao 2025)')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.4]) 
plt.xticks([0,0.1,0.2,0.3,0.4]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,1.6]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg10_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_neg10_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_neg10_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_neg10_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_neg10_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_neg10_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_neg10_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_neg10_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_neg10_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_neg10_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_neg10_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_neg10_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_neg10_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_neg10_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_neg10_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_neg10_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_neg10_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_neg10_west_turbulent_inflow,
}

DuraMAT_tiltneg10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tiltneg10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tiltneg10deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_neg10_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_neg10_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_neg10_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_neg10_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_neg10_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_neg10_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_neg10_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_neg10_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_neg10_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_neg10_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()



Windspeed_neg5_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -2.5) & (Tracker_angle_drive_vector > -7.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -2.5) & (Tracker_angle_drive_vector > -7.5))[1]

# Turbulent inflow 10-min period (-5 deg)

index_10min_neg5_west_turbulent_inflow = 11749
#index_10min_neg5_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_neg5_west_turbulent_inflow = time_index_datetime[index_10min_neg5_west_turbulent_inflow]
time_series_10min_neg5_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_neg5_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_neg5_west_turbulent_inflow = Sonic_1_u[index_10min_neg5_west_turbulent_inflow,:]
Sonic_1_v_10min_neg5_west_turbulent_inflow = Sonic_1_v[index_10min_neg5_west_turbulent_inflow,:]
Sonic_1_w_10min_neg5_west_turbulent_inflow = Sonic_1_w[index_10min_neg5_west_turbulent_inflow,:]
Sonic_1_t_10min_neg5_west_turbulent_inflow = Sonic_1_Temperature[index_10min_neg5_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_neg5_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_neg5_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_neg5_west_turbulent_inflow,:]
Tracker_angle_drive_10min_neg5_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg5_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_neg5_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_neg5_west_turbulent_inflow)

Q_Drive_North_10min_neg5_west_turbulent_inflow = Q_Drive_North[index_10min_neg5_west_turbulent_inflow,:]
Panel_defl_mid_10min_neg5_west_turbulent_inflow = Panel_defl_mid[index_10min_neg5_west_turbulent_inflow,:]
AccNW_X_10min_neg5_west_turbulent_inflow = AccNW_X[index_10min_neg5_west_turbulent_inflow,:]
AccNW_Y_10min_neg5_west_turbulent_inflow = AccNW_Y[index_10min_neg5_west_turbulent_inflow,:]
AccNE_X_10min_neg5_west_turbulent_inflow = AccNE_X[index_10min_neg5_west_turbulent_inflow,:]
AccNE_Y_10min_neg5_west_turbulent_inflow = AccNE_Y[index_10min_neg5_west_turbulent_inflow,:]

Drag_force_10min_neg5_west_turbulent_inflow = Q_Drive_North_10min_neg5_west_turbulent_inflow*np.sin(np.radians(5))/(0.25*4.12)
Lift_force_10min_neg5_west_turbulent_inflow = -1*Q_Drive_North_10min_neg5_west_turbulent_inflow*np.cos(np.radians(5))/(0.25*4.12)

Tracker_angle_drive_10min_neg5_west_turbulent_inflow = Tracker_angle_drive[index_10min_neg5_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_neg5_west_turbulent_inflow = Q_Drive_North[index_10min_neg5_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg5_west_turbulent_inflow)))/(0.25*4.12)
Lift_force_tracker_angle_10min_neg5_west_turbulent_inflow = -1*Q_Drive_North[index_10min_neg5_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg5_west_turbulent_inflow)))/(0.25*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow = (Drag_force_tracker_angle_10min_neg5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow = (Lift_force_tracker_angle_10min_neg5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow = (Q_Drive_North_10min_neg5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow**2*A_north*4.12)

Pier_bending_moment_10min_neg5_west_turbulent_inflow = Pier_bending[index_10min_neg5_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow = (Pier_bending_moment_10min_neg5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow**2*0.5*A_north*4.12)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.4]) 
plt.xticks([0,0.1,0.2,0.3,0.4]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,3]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = -5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,1.2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg5_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_neg5_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_neg5_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_neg5_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_neg5_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_neg5_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_neg5_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_neg5_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_neg5_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_neg5_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_neg5_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_neg5_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_neg5_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_neg5_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_neg5_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_neg5_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_neg5_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_neg5_west_turbulent_inflow,
}

DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tiltneg5deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_neg5_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_neg5_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_neg5_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_neg5_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_neg5_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_neg5_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_neg5_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_neg5_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_neg5_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_neg5_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()





Windspeed_0_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 2.5) & (Tracker_angle_drive_vector > -2.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 2.5) & (Tracker_angle_drive_vector > -2.5))[1]

# Turbulent inflow 10-min period (0 deg)

index_10min_0_west_turbulent_inflow = 8050
#index_10min_0_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_0_west_turbulent_inflow = time_index_datetime[index_10min_0_west_turbulent_inflow]
time_series_10min_0_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_0_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_0_west_turbulent_inflow = Sonic_1_u[index_10min_0_west_turbulent_inflow,:]
Sonic_1_v_10min_0_west_turbulent_inflow = Sonic_1_v[index_10min_0_west_turbulent_inflow,:]
Sonic_1_w_10min_0_west_turbulent_inflow = Sonic_1_w[index_10min_0_west_turbulent_inflow,:]
Sonic_1_t_10min_0_west_turbulent_inflow = Sonic_1_Temperature[index_10min_0_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_0_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_0_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_0_west_turbulent_inflow,:]
Tracker_angle_drive_10min_0_west_turbulent_inflow = Tracker_angle_drive[index_10min_0_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_0_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_0_west_turbulent_inflow)

Q_Drive_North_10min_0_west_turbulent_inflow = Q_Drive_North[index_10min_0_west_turbulent_inflow,:]
Panel_defl_mid_10min_0_west_turbulent_inflow = Panel_defl_mid[index_10min_0_west_turbulent_inflow,:]
AccNW_X_10min_0_west_turbulent_inflow = AccNW_X[index_10min_0_west_turbulent_inflow,:]
AccNW_Y_10min_0_west_turbulent_inflow = AccNW_Y[index_10min_0_west_turbulent_inflow,:]
AccNE_X_10min_0_west_turbulent_inflow = AccNE_X[index_10min_0_west_turbulent_inflow,:]
AccNE_Y_10min_0_west_turbulent_inflow = AccNE_Y[index_10min_0_west_turbulent_inflow,:]

Drag_force_10min_0_west_turbulent_inflow = Q_Drive_North_10min_0_west_turbulent_inflow*np.sin(np.radians(0))/(0.3*4.12)
Lift_force_10min_0_west_turbulent_inflow = -1*Q_Drive_North_10min_0_west_turbulent_inflow*np.cos(np.radians(0))/(0.3*4.12)

Tracker_angle_drive_10min_0_west_turbulent_inflow = Tracker_angle_drive[index_10min_0_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_0_west_turbulent_inflow = Q_Drive_North[index_10min_0_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_0_west_turbulent_inflow)))/(0.3*4.12)
Lift_force_tracker_angle_10min_0_west_turbulent_inflow = -1*Q_Drive_North[index_10min_0_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_0_west_turbulent_inflow)))/(0.3*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow = (Drag_force_tracker_angle_10min_0_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow = (Lift_force_tracker_angle_10min_0_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow = (Q_Drive_North_10min_0_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_10min_0_west_turbulent_inflow = Pier_bending[index_10min_0_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow = (Pier_bending_moment_10min_0_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow**2*0.5*A_north*4.12)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 0°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFx_mean_Bao[4]), color='red', linestyle='--', linewidth=1.5,label='Mean 0° (Bao 2025)')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.02]) 
plt.xticks([0,0.005,0.01,0.015,0.02]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 0°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(CFz_mean_Bao[4]), color='red', linestyle='--', linewidth=1.5,label='Mean 0° (Bao 2025)')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,1]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 0°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[4]), color='red', linestyle='--', linewidth=1.5,label='Mean 0° (Bao 2025)')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.4]) 
plt.xticks([0,0.1,0.2,0.3,0.4]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 0°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.2,0.4,0.6,0.8]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_0_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_0_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_0_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_0_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_0_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_0_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_0_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_0_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_0_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_0_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_0_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_0_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_0_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_0_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_0_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_0_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_0_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_0_west_turbulent_inflow,
}

DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt0deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_0_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_0_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_0_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_0_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_0_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_0_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_0_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_0_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_0_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_0_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()




Windspeed_5_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 7.5) & (Tracker_angle_drive_vector > 2.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 7.5) & (Tracker_angle_drive_vector > 2.5))[1]

# Turbulent inflow 10-min period (5 deg)

index_10min_5_west_turbulent_inflow = 6240
#index_10min_5_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_5_west_turbulent_inflow = time_index_datetime[index_10min_5_west_turbulent_inflow]
time_series_10min_5_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_5_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_5_west_turbulent_inflow = Sonic_1_u[index_10min_5_west_turbulent_inflow,:]
Sonic_1_v_10min_5_west_turbulent_inflow = Sonic_1_v[index_10min_5_west_turbulent_inflow,:]
Sonic_1_w_10min_5_west_turbulent_inflow = Sonic_1_w[index_10min_5_west_turbulent_inflow,:]
Sonic_1_t_10min_5_west_turbulent_inflow = Sonic_1_Temperature[index_10min_5_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_5_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_5_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_5_west_turbulent_inflow,:]
Tracker_angle_drive_10min_5_west_turbulent_inflow = Tracker_angle_drive[index_10min_5_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_5_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_5_west_turbulent_inflow)

Q_Drive_North_10min_5_west_turbulent_inflow = Q_Drive_North[index_10min_5_west_turbulent_inflow,:]
Panel_defl_mid_10min_5_west_turbulent_inflow = Panel_defl_mid[index_10min_5_west_turbulent_inflow,:]
AccNW_X_10min_5_west_turbulent_inflow = AccNW_X[index_10min_5_west_turbulent_inflow,:]
AccNW_Y_10min_5_west_turbulent_inflow = AccNW_Y[index_10min_5_west_turbulent_inflow,:]
AccNE_X_10min_5_west_turbulent_inflow = AccNE_X[index_10min_5_west_turbulent_inflow,:]
AccNE_Y_10min_5_west_turbulent_inflow = AccNE_Y[index_10min_5_west_turbulent_inflow,:]

Drag_force_10min_5_west_turbulent_inflow = -1*Q_Drive_North_10min_5_west_turbulent_inflow*np.sin(np.radians(5))/(0.25*4.12)
Lift_force_10min_5_west_turbulent_inflow = -1*Q_Drive_North_10min_5_west_turbulent_inflow*np.cos(np.radians(5))/(0.25*4.12)

Tracker_angle_drive_10min_5_west_turbulent_inflow = Tracker_angle_drive[index_10min_5_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_5_west_turbulent_inflow = -1*Q_Drive_North[index_10min_5_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_5_west_turbulent_inflow)))/(0.25*4.12)
Lift_force_tracker_angle_10min_5_west_turbulent_inflow = -1*Q_Drive_North[index_10min_5_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_5_west_turbulent_inflow)))/(0.25*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Drag_force_tracker_angle_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Lift_force_tracker_angle_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Q_Drive_North_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_10min_5_west_turbulent_inflow = Pier_bending[index_10min_5_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow = (Pier_bending_moment_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*0.5*A_north*4.12)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.4]) 
plt.xticks([0,0.1,0.2,0.3,0.4]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,3]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 5°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2.4]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2,2.2,2.4]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()



# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_5_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_5_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_5_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_5_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_5_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_5_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_5_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_5_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_5_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_5_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_5_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_5_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_5_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_5_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_5_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_5_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_5_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_5_west_turbulent_inflow,
}

DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt5deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_5_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_5_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_5_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_5_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_5_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_5_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_5_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_5_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_5_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()





Windspeed_10_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 12.5) & (Tracker_angle_drive_vector > 7.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 12.5) & (Tracker_angle_drive_vector > 7.5))[1]

# Turbulent inflow 10-min period (10 deg)

index_10min_10_west_turbulent_inflow = 5933
time_series_start_10min_10_west_turbulent_inflow = time_index_datetime[index_10min_10_west_turbulent_inflow]
time_series_10min_10_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_10_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_10_west_turbulent_inflow = Sonic_1_u[index_10min_10_west_turbulent_inflow,:]
Sonic_1_v_10min_10_west_turbulent_inflow = Sonic_1_v[index_10min_10_west_turbulent_inflow,:]
Sonic_1_w_10min_10_west_turbulent_inflow = Sonic_1_w[index_10min_10_west_turbulent_inflow,:]
Sonic_1_t_10min_10_west_turbulent_inflow = Sonic_1_Temperature[index_10min_10_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_10_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_10_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_10_west_turbulent_inflow,:]
Tracker_angle_drive_10min_10_west_turbulent_inflow = Tracker_angle_drive[index_10min_10_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_10_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_10_west_turbulent_inflow)

Q_Drive_North_10min_10_west_turbulent_inflow = Q_Drive_North[index_10min_10_west_turbulent_inflow,:]
Panel_defl_mid_10min_10_west_turbulent_inflow = Panel_defl_mid[index_10min_10_west_turbulent_inflow,:]
AccNW_X_10min_10_west_turbulent_inflow = AccNW_X[index_10min_10_west_turbulent_inflow,:]
AccNW_Y_10min_10_west_turbulent_inflow = AccNW_Y[index_10min_10_west_turbulent_inflow,:]
AccNE_X_10min_10_west_turbulent_inflow = AccNE_X[index_10min_10_west_turbulent_inflow,:]
AccNE_Y_10min_10_west_turbulent_inflow = AccNE_Y[index_10min_10_west_turbulent_inflow,:]

Drag_force_10min_10_west_turbulent_inflow = -1*Q_Drive_North_10min_10_west_turbulent_inflow*np.sin(np.radians(10))/(0.2*4.12)
Lift_force_10min_10_west_turbulent_inflow = -1*Q_Drive_North_10min_10_west_turbulent_inflow*np.cos(np.radians(10))/(0.2*4.12)

Tracker_angle_drive_10min_10_west_turbulent_inflow = Tracker_angle_drive[index_10min_10_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_10_west_turbulent_inflow = -1*Q_Drive_North[index_10min_10_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_10_west_turbulent_inflow)))/(0.2*4.12)
Lift_force_tracker_angle_10min_10_west_turbulent_inflow = -1*Q_Drive_North[index_10min_10_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_10_west_turbulent_inflow)))/(0.2*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow = (Drag_force_tracker_angle_10min_10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow = (Lift_force_tracker_angle_10min_10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow = (Q_Drive_North_10min_10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_10min_10_west_turbulent_inflow = Pier_bending[index_10min_10_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow = (Pier_bending_moment_10min_10_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow**2*0.5*A_north*4.12)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.4]) 
plt.xticks([0,0.1,0.2,0.3,0.4]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,3]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 10°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2.6]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2,2.2,2.4,2.6]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()



# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_10_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_10_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_10_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_10_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_10_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_10_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_10_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_10_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_10_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_10_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_10_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_10_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_10_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_10_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_10_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_10_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_10_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_10_west_turbulent_inflow,
}

DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt10deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_10_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_10_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_10_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_10_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_10_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_10_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_10_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_10_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_10_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_10_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()




Windspeed_20_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5))[1]

# Turbulent inflow 10-min period (20 deg)

index_10min_20_west_turbulent_inflow = 12267
#index_10min_20_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_20_west_turbulent_inflow = time_index_datetime[index_10min_20_west_turbulent_inflow]
time_series_10min_20_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_20_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)


Sonic_1_u_10min_20_west_turbulent_inflow = Sonic_1_u[index_10min_20_west_turbulent_inflow,:]
Sonic_1_v_10min_20_west_turbulent_inflow = Sonic_1_v[index_10min_20_west_turbulent_inflow,:]
Sonic_1_w_10min_20_west_turbulent_inflow = Sonic_1_w[index_10min_20_west_turbulent_inflow,:]
Sonic_1_t_10min_20_west_turbulent_inflow = Sonic_1_Temperature[index_10min_20_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_20_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_20_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_20_west_turbulent_inflow,:]
Tracker_angle_drive_10min_20_west_turbulent_inflow = Tracker_angle_drive[index_10min_20_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_20_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_20_west_turbulent_inflow)


fig, ax = plt.subplots()
ax.plot(time_series_10min_20_west_turbulent_inflow,Sonic_1_u_10min_20_west_turbulent_inflow,label= 'u (m/s)')
ax.plot(time_series_10min_20_west_turbulent_inflow,Sonic_1_v_10min_20_west_turbulent_inflow,label= 'v (m/s)')
ax.plot(time_series_10min_20_west_turbulent_inflow,Sonic_1_w_10min_20_west_turbulent_inflow,label= 'w (m/s)')
ax.plot(time_series_10min_20_west_turbulent_inflow,Sonic_1_t_10min_20_west_turbulent_inflow,label= 'T (°C)')
ax.set_xlabel('Time')
ax.set_ylabel('Sonic anemometer data')
ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10)
ax.set_ylim([-20,15])
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

#fig.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d %H:%M'))
#fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))

Q_Drive_North_10min_20_west_turbulent_inflow = Q_Drive_North[index_10min_20_west_turbulent_inflow,:]
Panel_defl_mid_10min_20_west_turbulent_inflow = Panel_defl_mid[index_10min_20_west_turbulent_inflow,:]
AccNW_X_10min_20_west_turbulent_inflow = AccNW_X[index_10min_20_west_turbulent_inflow,:]
AccNW_Y_10min_20_west_turbulent_inflow = AccNW_Y[index_10min_20_west_turbulent_inflow,:]
AccNE_X_10min_20_west_turbulent_inflow = AccNE_X[index_10min_20_west_turbulent_inflow,:]
AccNE_Y_10min_20_west_turbulent_inflow = AccNE_Y[index_10min_20_west_turbulent_inflow,:]

Drag_force_10min_20_west_turbulent_inflow = -1*Q_Drive_North_10min_20_west_turbulent_inflow*np.sin(np.radians(20))/(0.15*4.12)
Lift_force_10min_20_west_turbulent_inflow = -1*Q_Drive_North_10min_20_west_turbulent_inflow*np.cos(np.radians(20))/(0.15*4.12)

Tracker_angle_drive_10min_20_west_turbulent_inflow = Tracker_angle_drive[index_10min_20_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_20_west_turbulent_inflow = -1*Q_Drive_North[index_10min_20_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_20_west_turbulent_inflow)))/(0.15*4.12)
Lift_force_tracker_angle_10min_20_west_turbulent_inflow = -1*Q_Drive_North[index_10min_20_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_20_west_turbulent_inflow)))/(0.15*4.12)

fig, ax = plt.subplots()
ax.plot(time_series_10min_20_west_turbulent_inflow,Q_Drive_North_10min_20_west_turbulent_inflow,label= 'Drive torque (kNm)')
ax.plot(time_series_10min_20_west_turbulent_inflow,Panel_defl_mid_10min_20_west_turbulent_inflow,label= 'Panel deflection (mm)')
ax.set_xlabel('Time')
ax.set_ylabel('Loads data')
ax.legend(fontsize = 9, loc='upper right')
ax.set_ylim([-10,12.5])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

fig, ax = plt.subplots()
ax.plot(time_series_10min_20_west_turbulent_inflow,AccNW_X_10min_20_west_turbulent_inflow,label= 'NW X (g)')
ax.plot(time_series_10min_20_west_turbulent_inflow,AccNW_Y_10min_20_west_turbulent_inflow,label= 'NW Y (g)')
ax.set_xlabel('Time')
ax.set_ylabel('Acceleration data')
ax.legend(fontsize = 9, loc='upper left')
ax.set_ylim([-1.5,1.5])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow = (Drag_force_tracker_angle_10min_20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow = (Lift_force_tracker_angle_10min_20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow = (Q_Drive_North_10min_20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow**2*A_north*4.12)
Pier_bending_moment_10min_20_west_turbulent_inflow = Pier_bending[index_10min_20_west_turbulent_inflow,:]
Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow = (Pier_bending_moment_10min_20_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow**2*0.5*A_north*4.12)



from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=0.48, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=1.03, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=abs(Ctorque_mean_Bao[5]), color='red', linestyle='--', linewidth=1.5,label='Mean 15° (Bao 2025)')
plt.axvline(x=0.126, color='magenta', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow))
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), 100)
plt.hist(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2.4]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2,2.2,2.4]) 
plt.xlabel('Pier bending moment coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()



# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)','Pier bending moment (kNm)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_20_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_20_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_20_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_20_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_20_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_20_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_20_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_20_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_20_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_20_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_20_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_20_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_20_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_20_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_20_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_20_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_20_west_turbulent_inflow,
    column_names[18]: Pier_bending_moment_10min_20_west_turbulent_inflow,
}

DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries.csv', index=False)





Windspeed_5_west_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 7.5) & (Tracker_angle_drive_vector > 2.5)]
index_west_U10 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 7.5) & (Tracker_angle_drive_vector > 2.5))[1]

# Turbulent inflow 10-min period (20 deg)

index_10min_5_west_turbulent_inflow = 13634
#index_10min_5_west_turbulent_inflow = 12334   tracker moves from 20 deg to 40 deg during 10 min period
time_series_start_10min_5_west_turbulent_inflow = time_index_datetime[index_10min_5_west_turbulent_inflow]
time_series_10min_5_west_turbulent_inflow = pd.date_range(
    start=time_series_start_10min_5_west_turbulent_inflow,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

from zoneinfo import ZoneInfo
# If they don’t already have a timezone, first set tzinfo=UTC
time_series_utc_10min_5_west_turbulent_inflow = [ts.replace(tzinfo=ZoneInfo("UTC")) for ts in time_series_10min_5_west_turbulent_inflow]

# Then convert to Denver time
time_series_local_10min_5_west_turbulent_inflow = [ts.astimezone(ZoneInfo("America/Denver")) for ts in time_series_utc_10min_5_west_turbulent_inflow]

Sonic_1_u_10min_5_west_turbulent_inflow = Sonic_1_u[index_10min_5_west_turbulent_inflow,:]
Sonic_1_v_10min_5_west_turbulent_inflow = Sonic_1_v[index_10min_5_west_turbulent_inflow,:]
Sonic_1_w_10min_5_west_turbulent_inflow = Sonic_1_w[index_10min_5_west_turbulent_inflow,:]
Sonic_1_t_10min_5_west_turbulent_inflow = Sonic_1_Temperature[index_10min_5_west_turbulent_inflow,:]

Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow = Sonic_1_3DWindSpeed[index_10min_5_west_turbulent_inflow,:]
Sonic_1_WindDirection_10min_5_west_turbulent_inflow = Sonic_1_WindDirection[index_10min_5_west_turbulent_inflow,:]
Tracker_angle_drive_10min_5_west_turbulent_inflow = Tracker_angle_drive[index_10min_5_west_turbulent_inflow,:]

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.figure()
plt.plot(Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow)
plt.figure()
plt.plot(Sonic_1_WindDirection_10min_5_west_turbulent_inflow)
plt.figure()
plt.plot(Tracker_angle_drive_10min_5_west_turbulent_inflow)


fig, ax = plt.subplots()
ax.plot(time_series_10min_5_west_turbulent_inflow,Sonic_1_u_10min_5_west_turbulent_inflow,label= 'u (m/s)')
ax.plot(time_series_10min_5_west_turbulent_inflow,Sonic_1_v_10min_5_west_turbulent_inflow,label= 'v (m/s)')
ax.plot(time_series_10min_5_west_turbulent_inflow,Sonic_1_w_10min_5_west_turbulent_inflow,label= 'w (m/s)')
ax.plot(time_series_10min_5_west_turbulent_inflow,Sonic_1_t_10min_5_west_turbulent_inflow,label= 'T (°C)')
ax.set_xlabel('Time')
ax.set_ylabel('Sonic anemometer data')
ax.legend(fontsize = 9, loc='upper right')
ax.set_ylim([-30,20])
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

#fig.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d %H:%M'))
#fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))

Q_Drive_North_10min_5_west_turbulent_inflow = Q_Drive_North[index_10min_5_west_turbulent_inflow,:]
Panel_defl_mid_10min_5_west_turbulent_inflow = Panel_defl_mid[index_10min_5_west_turbulent_inflow,:]
AccNW_X_10min_5_west_turbulent_inflow = AccNW_X[index_10min_5_west_turbulent_inflow,:]
AccNW_Y_10min_5_west_turbulent_inflow = AccNW_Y[index_10min_5_west_turbulent_inflow,:]
AccNE_X_10min_5_west_turbulent_inflow = AccNE_X[index_10min_5_west_turbulent_inflow,:]
AccNE_Y_10min_5_west_turbulent_inflow = AccNE_Y[index_10min_5_west_turbulent_inflow,:]

Drag_force_10min_5_west_turbulent_inflow = -1*Q_Drive_North_10min_5_west_turbulent_inflow*np.sin(np.radians(5))/(0.3*4.12)
Lift_force_10min_5_west_turbulent_inflow = -1*Q_Drive_North_10min_5_west_turbulent_inflow*np.cos(np.radians(5))/(0.3*4.12)

Tracker_angle_drive_10min_5_west_turbulent_inflow = Tracker_angle_drive[index_10min_5_west_turbulent_inflow,:]
Drag_force_tracker_angle_10min_5_west_turbulent_inflow = -1*Q_Drive_North[index_10min_5_west_turbulent_inflow,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_5_west_turbulent_inflow)))/(0.3*4.12)
Lift_force_tracker_angle_10min_5_west_turbulent_inflow = -1*Q_Drive_North[index_10min_5_west_turbulent_inflow,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_5_west_turbulent_inflow)))/(0.3*4.12)

fig, ax = plt.subplots()
ax.plot(time_series_10min_5_west_turbulent_inflow,Q_Drive_North_10min_5_west_turbulent_inflow,label= 'Drive torque (kNm)')
ax.plot(time_series_10min_5_west_turbulent_inflow,Panel_defl_mid_10min_5_west_turbulent_inflow,label= 'Panel deflection (mm)')
ax.set_xlabel('Time')
ax.set_ylabel('Loads data')
ax.legend(fontsize = 9, loc='upper right')
ax.set_ylim([-25,20])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

fig, ax = plt.subplots()
ax.plot(time_series_10min_5_west_turbulent_inflow,AccNW_X_10min_5_west_turbulent_inflow,label= 'NW X (g)')
ax.plot(time_series_10min_5_west_turbulent_inflow,AccNW_Y_10min_5_west_turbulent_inflow,label= 'NW Y (g)')
ax.set_xlabel('Time')
ax.set_ylabel('Acceleration data')
ax.legend(fontsize = 9, loc='upper right')
ax.set_ylim([-6,6])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Drag_force_tracker_angle_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north)
Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Lift_force_tracker_angle_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north)
Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow = (Q_Drive_North_10min_5_west_turbulent_inflow*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_5_west_turbulent_inflow**2*A_north*4.12)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()





from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc_neg5, scale_neg5 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu_neg5, sigma_neg5 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x_neg5 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p_neg5 = norm.pdf(x_neg5, mu_neg5, sigma_neg5)

loc_neg10, scale_neg10 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu_neg10, sigma_neg10 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x_neg10 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p_neg10 = norm.pdf(x_neg10, mu_neg10, sigma_neg10)

loc_neg20, scale_neg20 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu_neg20, sigma_neg20 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x_neg20 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p_neg20 = norm.pdf(x_neg20, mu_neg20, sigma_neg20)

loc_neg40, scale_neg40 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu_neg40, sigma_neg40 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x_neg40 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p_neg40 = norm.pdf(x_neg40, mu_neg40, sigma_neg40)

loc_0, scale_0 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu_0, sigma_0 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x_0 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p_0 = norm.pdf(x_0, mu_0, sigma_0)

loc_5, scale_5 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
mu_5, sigma_5 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
x_5 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p_5 = norm.pdf(x_5, mu_5, sigma_5)

loc_10, scale_10 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu_10, sigma_10 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x_10 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p_10 = norm.pdf(x_10, mu_10, sigma_10)

loc_20, scale_20 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu_20, sigma_20 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x_20 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p_20 = norm.pdf(x_20, mu_20, sigma_20)

loc_40, scale_40 = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu_40, sigma_40 = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x_40 = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p_40 = norm.pdf(x_40, mu_40, sigma_40)



from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc_lift_neg5, scale_lift_neg5 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu_lift_neg5, sigma_lift_neg5 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x_lift_neg5 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p_lift_neg5 = norm.pdf(x_lift_neg5, mu_lift_neg5, sigma_lift_neg5)

loc_lift_neg10, scale_lift_neg10 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu_lift_neg10, sigma_lift_neg10 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x_lift_neg10 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p_lift_neg10 = norm.pdf(x_lift_neg10, mu_lift_neg10, sigma_lift_neg10)

loc_lift_neg20, scale_lift_neg20 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu_lift_neg20, sigma_lift_neg20 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x_lift_neg20 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p_lift_neg20 = norm.pdf(x_lift_neg20, mu_lift_neg20, sigma_lift_neg20)

loc_lift_neg40, scale_lift_neg40 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu_lift_neg40, sigma_lift_neg40 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x_lift_neg40 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p_lift_neg40 = norm.pdf(x_lift_neg40, mu_lift_neg40, sigma_lift_neg40)

loc_lift_0, scale_lift_0 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu_lift_0, sigma_lift_0 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x_lift_0 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p_lift_0 = norm.pdf(x_lift_0, mu_lift_0, sigma_lift_0)

loc_lift_5, scale_lift_5 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
mu_lift_5, sigma_lift_5 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
x_lift_5 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p_lift_5 = norm.pdf(x_lift_5, mu_lift_5, sigma_lift_5)

loc_lift_10, scale_lift_10 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu_lift_10, sigma_lift_10 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x_lift_10 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p_lift_10 = norm.pdf(x_lift_10, mu_lift_10, sigma_lift_10)

loc_lift_20, scale_lift_20 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu_lift_20, sigma_lift_20 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x_lift_20 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p_lift_20 = norm.pdf(x_lift_20, mu_lift_20, sigma_lift_20)

loc_lift_40, scale_lift_40 = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu_lift_40, sigma_lift_40 = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x_lift_40 = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p_lift_40 = norm.pdf(x_lift_40, mu_lift_40, sigma_lift_40)


from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc_torque_neg5, scale_torque_neg5 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
mu_torque_neg5, sigma_torque_neg5 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))
x_torque_neg5 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow)), 100)
p_torque_neg5 = norm.pdf(x_torque_neg5, mu_torque_neg5, sigma_torque_neg5)

loc_torque_neg10, scale_torque_neg10 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
mu_torque_neg10, sigma_torque_neg10 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))
x_torque_neg10 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow)), 100)
p_torque_neg10 = norm.pdf(x_torque_neg10, mu_torque_neg10, sigma_torque_neg10)

loc_torque_neg20, scale_torque_neg20 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
mu_torque_neg20, sigma_torque_neg20 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))
x_torque_neg20 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow)), 100)
p_torque_neg20 = norm.pdf(x_torque_neg20, mu_torque_neg20, sigma_torque_neg20)

loc_torque_neg40, scale_torque_neg40 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
mu_torque_neg40, sigma_torque_neg40 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))
x_torque_neg40 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow)), 100)
p_torque_neg40 = norm.pdf(x_torque_neg40, mu_torque_neg40, sigma_torque_neg40)

loc_torque_0, scale_torque_0 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
mu_torque_0, sigma_torque_0 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))
x_torque_0 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow)), 100)
p_torque_0 = norm.pdf(x_torque_0, mu_torque_0, sigma_torque_0)

loc_torque_5, scale_torque_5 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
mu_torque_5, sigma_torque_5 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow[np.isfinite(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)]))
x_torque_5 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow)), 100)
p_torque_5 = norm.pdf(x_torque_5, mu_torque_5, sigma_torque_5)

loc_torque_10, scale_torque_10 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
mu_torque_10, sigma_torque_10 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow))
x_torque_10 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow)), 100)
p_torque_10 = norm.pdf(x_torque_10, mu_torque_10, sigma_torque_10)

loc_torque_20, scale_torque_20 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
mu_torque_20, sigma_torque_20 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow))
x_torque_20 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow)), 100)
p_torque_20 = norm.pdf(x_torque_20, mu_torque_20, sigma_torque_20)

loc_torque_40, scale_torque_40 = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
mu_torque_40, sigma_torque_40 = norm.fit(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow))
x_torque_40 = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), max(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow)), 100)
p_torque_40 = norm.pdf(x_torque_40, mu_torque_40, sigma_torque_40)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc_moment_neg5, scale_moment_neg5 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow))
mu_moment_neg5, sigma_moment_neg5 = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow))
x_moment_neg5 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow)), 100)
p_moment_neg5 = norm.pdf(x_moment_neg5, mu_moment_neg5, sigma_moment_neg5)

loc_moment_neg10, scale_moment_neg10 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow))
mu_moment_neg10, sigma_moment_neg10 = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow))
x_moment_neg10 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow)), 100)
p_moment_neg10 = norm.pdf(x_moment_neg10, mu_moment_neg10, sigma_moment_neg10)

loc_moment_neg20, scale_moment_neg20 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow))
mu_moment_neg20, sigma_moment_neg20 = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow))
x_moment_neg20 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow)), 100)
p_moment_neg20 = norm.pdf(x_moment_neg20, mu_moment_neg20, sigma_moment_neg20)

loc_moment_neg40, scale_moment_neg40 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow))
mu_moment_neg40, sigma_moment_neg40 = norm.fit(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow))
x_moment_neg40 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow)), 100)
p_moment_neg40 = norm.pdf(x_moment_neg40, mu_moment_neg40, sigma_moment_neg40)

loc_moment_0, scale_moment_0 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))
mu_moment_0, sigma_moment_0 = norm.fit(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))
x_moment_0 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow)), 100)
p_moment_0 = norm.pdf(x_moment_0, mu_moment_0, sigma_moment_0)

loc_moment_5, scale_moment_5 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow[np.isfinite(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)]))
mu_moment_5, sigma_moment_5 = norm.fit(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow[np.isfinite(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)]))
x_moment_5 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow)), 100)
p_moment_5 = norm.pdf(x_moment_5, mu_moment_5, sigma_moment_5)

loc_moment_10, scale_moment_10 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow))
mu_moment_10, sigma_moment_10 = norm.fit(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow))
x_moment_10 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow)), 100)
p_moment_10 = norm.pdf(x_moment_10, mu_moment_10, sigma_moment_10)

loc_moment_20, scale_moment_20 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow))
mu_moment_20, sigma_moment_20 = norm.fit(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow))
x_moment_20 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow)), 100)
p_moment_20 = norm.pdf(x_moment_20, mu_moment_20, sigma_moment_20)

loc_moment_40, scale_moment_40 = gumbel_r.fit(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow))
mu_moment_40, sigma_moment_40 = norm.fit(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow))
x_moment_40 = np.linspace(min(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), max(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow)), 100)
p_moment_40 = norm.pdf(x_moment_40, mu_moment_40, sigma_moment_40)


Tracker_angle = [-40,-20,-10,-5,0,5,10,20,40]

mu_drag = [mu_neg40,mu_neg20,mu_neg10,mu_neg5,mu_0,mu_5,mu_10,mu_20,mu_40]
mu_lift = [mu_lift_neg40,mu_lift_neg20,mu_lift_neg10,mu_lift_neg5,mu_lift_0,mu_lift_5,mu_lift_10,mu_lift_20,mu_lift_40]
mu_torque = [mu_torque_neg40,mu_torque_neg20,mu_torque_neg10,mu_torque_neg5,mu_torque_0,mu_torque_5,mu_torque_10,mu_torque_20,mu_torque_40]
mu_moment = [mu_moment_neg40,mu_moment_neg20,mu_moment_neg10,mu_moment_neg5,mu_moment_0,mu_moment_5,mu_moment_10,mu_moment_20,mu_moment_40]

sigma_drag = [sigma_neg40,sigma_neg20,sigma_neg10,sigma_neg5,sigma_0,sigma_5,sigma_10,sigma_20,sigma_40]
sigma_lift = [sigma_lift_neg40,sigma_lift_neg20,sigma_lift_neg10,sigma_lift_neg5,sigma_lift_0,sigma_lift_5,sigma_lift_10,sigma_lift_20,sigma_lift_40]
sigma_torque = [sigma_torque_neg40,sigma_torque_neg20,sigma_torque_neg10,sigma_torque_neg5,sigma_torque_0,sigma_torque_5,sigma_torque_10,sigma_torque_20,sigma_torque_40]
sigma_moment = [sigma_moment_neg40,sigma_moment_neg20,sigma_moment_neg10,sigma_moment_neg5,sigma_moment_0,sigma_moment_5,sigma_moment_10,sigma_moment_20,sigma_moment_40]

norm_drag = [norm.ppf(0.99,mu_neg40,sigma_neg40),norm.ppf(0.99,mu_neg20,sigma_neg20),norm.ppf(0.99,mu_neg10,sigma_neg10),norm.ppf(0.99,mu_neg5,sigma_neg5),norm.ppf(0.99,mu_0,sigma_0),norm.ppf(0.99,mu_5,sigma_5),norm.ppf(0.99,mu_10,sigma_10),norm.ppf(0.99,mu_20,sigma_20),norm.ppf(0.99,mu_40,sigma_40)]
norm_lift = [norm.ppf(0.99,mu_lift_neg40,sigma_lift_neg40),norm.ppf(0.99,mu_lift_neg20,sigma_lift_neg20),norm.ppf(0.99,mu_lift_neg10,sigma_lift_neg10),norm.ppf(0.99,mu_lift_neg5,sigma_lift_neg5),norm.ppf(0.99,mu_lift_0,sigma_lift_0),norm.ppf(0.99,mu_lift_5,sigma_lift_5),norm.ppf(0.99,mu_lift_10,sigma_lift_10),norm.ppf(0.99,mu_lift_20,sigma_lift_20),norm.ppf(0.99,mu_lift_40,sigma_lift_40)]
norm_torque = [norm.ppf(0.99,mu_torque_neg40,sigma_torque_neg40),norm.ppf(0.99,mu_torque_neg20,sigma_torque_neg20),norm.ppf(0.99,mu_torque_neg10,sigma_torque_neg10),norm.ppf(0.99,mu_torque_neg5,sigma_torque_neg5),norm.ppf(0.99,mu_torque_0,sigma_torque_0),norm.ppf(0.99,mu_torque_5,sigma_torque_5),norm.ppf(0.99,mu_torque_10,sigma_torque_10),norm.ppf(0.99,mu_torque_20,sigma_torque_20),norm.ppf(0.99,mu_torque_40,sigma_torque_40)]
norm_moment = [norm.ppf(0.99,mu_moment_neg40,sigma_moment_neg40),norm.ppf(0.99,mu_moment_neg20,sigma_moment_neg20),norm.ppf(0.99,mu_moment_neg10,sigma_moment_neg10),norm.ppf(0.99,mu_moment_neg5,sigma_moment_neg5),norm.ppf(0.99,mu_moment_0,sigma_moment_0),norm.ppf(0.99,mu_moment_5,sigma_moment_5),norm.ppf(0.99,mu_moment_10,sigma_moment_10),norm.ppf(0.99,mu_moment_20,sigma_moment_20),norm.ppf(0.99,mu_moment_40,sigma_moment_40)]

gumbel_drag = [gumbel_r.ppf(0.99,loc_neg40,scale_neg40),gumbel_r.ppf(0.99,loc_neg20,scale_neg20),gumbel_r.ppf(0.99,loc_neg10,scale_neg10),gumbel_r.ppf(0.99,loc_neg5,scale_neg5),gumbel_r.ppf(0.99,loc_0,scale_0),gumbel_r.ppf(0.99,loc_5,scale_5),gumbel_r.ppf(0.99,loc_10,scale_10),gumbel_r.ppf(0.99,loc_20,scale_20),gumbel_r.ppf(0.99,loc_40,scale_40)]
gumbel_lift = [gumbel_r.ppf(0.99,loc_lift_neg40,scale_lift_neg40),gumbel_r.ppf(0.99,loc_lift_neg20,scale_lift_neg20),gumbel_r.ppf(0.99,loc_lift_neg10,scale_lift_neg10),gumbel_r.ppf(0.99,loc_lift_neg5,scale_lift_neg5),gumbel_r.ppf(0.99,loc_lift_0,scale_lift_0),gumbel_r.ppf(0.99,loc_lift_5,scale_lift_5),gumbel_r.ppf(0.99,loc_lift_10,scale_lift_10),gumbel_r.ppf(0.99,loc_lift_20,scale_lift_20),gumbel_r.ppf(0.99,loc_lift_40,scale_lift_40)]
gumbel_torque = [gumbel_r.ppf(0.99,loc_torque_neg40,scale_torque_neg40),gumbel_r.ppf(0.99,loc_torque_neg20,scale_torque_neg20),gumbel_r.ppf(0.99,loc_torque_neg10,scale_torque_neg10),gumbel_r.ppf(0.99,loc_torque_neg5,scale_torque_neg5),gumbel_r.ppf(0.99,loc_torque_0,scale_torque_0),gumbel_r.ppf(0.99,loc_torque_5,scale_torque_5),gumbel_r.ppf(0.99,loc_torque_10,scale_torque_10),gumbel_r.ppf(0.99,loc_torque_20,scale_torque_20),gumbel_r.ppf(0.99,loc_torque_40,scale_torque_40)]
gumbel_moment = [gumbel_r.ppf(0.99,loc_moment_neg40,scale_moment_neg40),gumbel_r.ppf(0.99,loc_moment_neg20,scale_moment_neg20),gumbel_r.ppf(0.99,loc_moment_neg10,scale_moment_neg10),gumbel_r.ppf(0.99,loc_moment_neg5,scale_moment_neg5),gumbel_r.ppf(0.99,loc_moment_0,scale_moment_0),gumbel_r.ppf(0.99,loc_moment_5,scale_moment_5),gumbel_r.ppf(0.99,loc_moment_10,scale_moment_10),gumbel_r.ppf(0.99,loc_moment_20,scale_moment_20),gumbel_r.ppf(0.99,loc_moment_40,scale_moment_40)]

peak_diff_drag = (np.array(gumbel_drag)-np.array(norm_drag))/np.array(norm_drag)
peak_diff_lift = (np.array(gumbel_lift)-np.array(norm_lift))/np.array(norm_lift)
peak_diff_torque = (np.array(gumbel_torque)-np.array(norm_torque))/np.array(norm_torque)
peak_diff_moment = (np.array(gumbel_moment)-np.array(norm_moment))/np.array(norm_moment)


plt.figure()
plt.scatter(Tracker_angle,mu_drag, label='Mean')
plt.scatter(Tracker_angle,norm_drag, label='Gaussian 0.99')
plt.scatter(Tracker_angle,gumbel_drag, label='Gumbel 0.99')
plt.scatter(Tilt_angle_force_Bao,CFx_mean_Bao,marker = 'v',s=15,color = 'black',label='Mean (Bao 2025)')
plt.scatter(25,0.48,marker = 's',color = 'black',s=15,label='Mean WT (Aly 2013)')
plt.scatter(25,1.69,marker = 'D',color = 'black',s=15,label='Peak WT (Aly 2013)')
plt.xlim([-50,50]) 
plt.xticks([-40,-20,-30,-20,-10,0,10,20,30,40])
plt.xlabel('Tracker angle (°)')
plt.ylabel('Drag coefficient')
plt.legend()
plt.show()

plt.figure()
plt.scatter(Tracker_angle,mu_lift, label='Mean')
plt.scatter(Tracker_angle,norm_lift, label='Gaussian 0.99')
plt.scatter(Tracker_angle,gumbel_lift, label='Gumbel 0.99')
plt.scatter(Tilt_angle_force_Bao,abs(np.array(CFz_mean_Bao)),marker = 'v',s=15,color = 'black',label='Mean (Bao 2025)')
plt.scatter(25,1.03,marker = 's',color = 'black',s = 15,label='Mean WT (Aly 2013)')
plt.scatter(25,3.625,marker = 'D',color = 'black',s = 15,label='Peak WT (Aly 2013)')
plt.xlim([-50,50]) 
plt.xticks([-40,-20,-30,-20,-10,0,10,20,30,40])
plt.xlabel('Tracker angle (°)')
plt.ylabel('Lift coefficient')
#plt.legend()
plt.show()

plt.figure()
plt.scatter(Tracker_angle,mu_torque, label='Mean')
plt.scatter(Tracker_angle,norm_torque, label='Gaussian 0.99')
plt.scatter(Tracker_angle,gumbel_torque, label='Gumbel 0.99')
plt.scatter(Tilt_angle_moment_Bao,abs(np.array(Ctorque_mean_Bao)),marker = 'v',s=15,color = 'black',label='Mean (Bao 2025)')
plt.scatter(25,0.126,marker = 's',color = 'black',s = 15,label='Mean WT (Aly 2013)')
plt.scatter(25,0.387,marker = 'D',color = 'black',s = 15,label='Peak WT (Aly 2013)')
plt.xlim([-50,50]) 
plt.xticks([-40,-20,-30,-20,-10,0,10,20,30,40])
plt.xlabel('Tracker angle (°)')
plt.ylabel('Torque coefficient')
#plt.legend()
plt.show()

plt.figure()
plt.scatter(Tracker_angle,mu_moment, label='Mean')
plt.scatter(Tracker_angle,norm_moment, label='Gaussian 0.99')
plt.scatter(Tracker_angle,gumbel_moment, label='Gumbel 0.99')
plt.xlim([-50,50]) 
plt.xticks([-40,-20,-30,-20,-10,0,10,20,30,40])
plt.xlabel('Tracker angle (°)')
plt.ylabel('Pier bending moment coefficient')
#plt.legend()
plt.show()


plt.figure()
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,4]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=200, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=400, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=200, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,4]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow), bins=200, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow), bins=200, weights=np.ones(len(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow), bins=200, weights=np.ones(len(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,4]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Pier bending moment coefficient')
plt.legend()
plt.show()


plt.figure()
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=200, weights=np.ones(len(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))/len(Drag_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,4]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=200, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=400, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=200, weights=np.ones(len(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))/len(Lift_force_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,4]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), bins=200, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(abs(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), bins=100, weights=np.ones(len(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow))/len(Torque_coefficient_tracker_angle_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.legend()
plt.show()

plt.figure()
plt.hist(abs(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow), bins=200, weights=np.ones(len(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(abs(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow), bins=100, weights=np.ones(len(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow))/len(Pier_bending_moment_coefficient_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2])
plt.xlabel('Pier bending moment coefficient')
plt.legend()
plt.show()

plt.figure()
plt.hist(Q_Drive_North_10min_0_west_turbulent_inflow, bins=100, weights=np.ones(len(Q_Drive_North_10min_0_west_turbulent_inflow))/len(Q_Drive_North_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(Q_Drive_North_10min_5_west_turbulent_inflow, bins=100, weights=np.ones(len(Q_Drive_North_10min_5_west_turbulent_inflow))/len(Q_Drive_North_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(Q_Drive_North_10min_10_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_10_west_turbulent_inflow))/len(Q_Drive_North_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(Q_Drive_North_10min_20_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_20_west_turbulent_inflow))/len(Q_Drive_North_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(Q_Drive_North_10min_40_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_40_west_turbulent_inflow))/len(Q_Drive_North_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
#plt.xlim([0,4]) 
#plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Drive torque north (kNm)')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_10min_0_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_0_west_turbulent_inflow))/len(Panel_defl_mid_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(Panel_defl_mid_10min_5_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_5_west_turbulent_inflow))/len(Panel_defl_mid_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(Panel_defl_mid_10min_10_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_10_west_turbulent_inflow))/len(Panel_defl_mid_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(Panel_defl_mid_10min_20_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_20_west_turbulent_inflow))/len(Panel_defl_mid_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(Panel_defl_mid_10min_40_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_40_west_turbulent_inflow))/len(Panel_defl_mid_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
#plt.xlim([0,4]) 
#plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Panel deflection (mm)')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(AccNW_X_10min_0_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_0_west_turbulent_inflow))/len(AccNW_X_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(AccNW_X_10min_5_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_5_west_turbulent_inflow))/len(AccNW_X_10min_5_west_turbulent_inflow), density=False,alpha=0.5, label='5°')
plt.hist(AccNW_X_10min_10_west_turbulent_inflow, bins=100, weights=np.ones(len(AccNW_X_10min_10_west_turbulent_inflow))/len(AccNW_X_10min_10_west_turbulent_inflow), density=False,alpha=0.5, label='10°')
plt.hist(AccNW_X_10min_20_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_20_west_turbulent_inflow))/len(AccNW_X_10min_20_west_turbulent_inflow), density=False,alpha=0.5, label='20°')
plt.hist(AccNW_X_10min_40_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_40_west_turbulent_inflow))/len(AccNW_X_10min_40_west_turbulent_inflow), density=False,alpha=0.5, label='40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([-1,1]) 
plt.xticks([-1,-0.8,-0.6,-0.4,-0.2,0,0.2,0.4,0.6,0.8,1]) 
plt.xlabel('Acceleration on panel NW corner (g)')
plt.ylabel('Probability density')
plt.legend()
plt.show()


plt.figure()
plt.hist(Q_Drive_North_10min_0_west_turbulent_inflow, bins=100, weights=np.ones(len(Q_Drive_North_10min_0_west_turbulent_inflow))/len(Q_Drive_North_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(Q_Drive_North_10min_neg5_west_turbulent_inflow, bins=100, weights=np.ones(len(Q_Drive_North_10min_neg5_west_turbulent_inflow))/len(Q_Drive_North_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(Q_Drive_North_10min_neg10_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_neg10_west_turbulent_inflow))/len(Q_Drive_North_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(Q_Drive_North_10min_neg20_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_neg20_west_turbulent_inflow))/len(Q_Drive_North_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(Q_Drive_North_10min_neg40_west_turbulent_inflow, bins=200, weights=np.ones(len(Q_Drive_North_10min_neg40_west_turbulent_inflow))/len(Q_Drive_North_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
#plt.xlim([0,4]) 
#plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Drive torque north (kNm)')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_10min_0_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_0_west_turbulent_inflow))/len(Panel_defl_mid_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(Panel_defl_mid_10min_neg5_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_neg5_west_turbulent_inflow))/len(Panel_defl_mid_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(Panel_defl_mid_10min_neg10_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_neg10_west_turbulent_inflow))/len(Panel_defl_mid_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(Panel_defl_mid_10min_neg20_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_neg20_west_turbulent_inflow))/len(Panel_defl_mid_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(Panel_defl_mid_10min_neg40_west_turbulent_inflow, bins=100, weights=np.ones(len(Panel_defl_mid_10min_neg40_west_turbulent_inflow))/len(Panel_defl_mid_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
#plt.xlim([0,4]) 
#plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4])
plt.xlabel('Panel deflection (mm)')
plt.ylabel('Probability density')
plt.legend()
plt.show()

plt.figure()
plt.hist(AccNW_X_10min_0_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_0_west_turbulent_inflow))/len(AccNW_X_10min_0_west_turbulent_inflow), density=False,alpha=0.5, label='0°')
plt.hist(AccNW_X_10min_neg5_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_neg5_west_turbulent_inflow))/len(AccNW_X_10min_neg5_west_turbulent_inflow), density=False,alpha=0.5, label='-5°')
plt.hist(AccNW_X_10min_neg10_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_neg10_west_turbulent_inflow))/len(AccNW_X_10min_neg10_west_turbulent_inflow), density=False,alpha=0.5, label='-10°')
plt.hist(AccNW_X_10min_neg20_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_neg20_west_turbulent_inflow))/len(AccNW_X_10min_neg20_west_turbulent_inflow), density=False,alpha=0.5, label='-20°')
plt.hist(AccNW_X_10min_neg40_west_turbulent_inflow, bins=200, weights=np.ones(len(AccNW_X_10min_neg40_west_turbulent_inflow))/len(AccNW_X_10min_neg40_west_turbulent_inflow), density=False,alpha=0.5, label='-40°')
#plt.plot(x_20, p_20, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
#plt.plot(x_20, gumbel_r.pdf(x_20, loc_20, scale_20), label='Gumbel PDF')
#plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
#plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([-1,1]) 
plt.xticks([-1,-0.8,-0.6,-0.4,-0.2,0,0.2,0.4,0.6,0.8,1]) 
plt.xlabel('Acceleration on panel NW corner (g)')
plt.ylabel('Probability density')
plt.legend()
plt.show()






# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)',]

# Define data for each column
data = {
    column_names[0]: time_series_10min_20_west_turbulent_inflow,
    column_names[1]: Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow,
    column_names[2]: Sonic_1_WindDirection_10min_20_west_turbulent_inflow,
    column_names[3]: Sonic_1_u_10min_20_west_turbulent_inflow,
    column_names[4]: Sonic_1_v_10min_20_west_turbulent_inflow,
    column_names[5]: Sonic_1_w_10min_20_west_turbulent_inflow,
    column_names[6]: Sonic_1_t_10min_20_west_turbulent_inflow,
    column_names[7]: Tracker_angle_drive_10min_20_west_turbulent_inflow,    
    column_names[8]: Q_Drive_North_10min_20_west_turbulent_inflow,
    column_names[9]: Panel_defl_mid_10min_20_west_turbulent_inflow,
    column_names[10]: Drag_force_10min_20_west_turbulent_inflow,
    column_names[11]: Lift_force_10min_20_west_turbulent_inflow,
    column_names[12]: Drag_force_tracker_angle_10min_20_west_turbulent_inflow,
    column_names[13]: Lift_force_tracker_angle_10min_20_west_turbulent_inflow,
    column_names[14]: AccNW_X_10min_20_west_turbulent_inflow,
    column_names[15]: AccNW_Y_10min_20_west_turbulent_inflow,
    column_names[16]: AccNE_X_10min_20_west_turbulent_inflow,
    column_names[17]: AccNE_Y_10min_20_west_turbulent_inflow,
}

DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries.to_csv('DuraMAT_tilt20deg_turbulent_inflow_10min_timeseries.csv', index=False)

Sonic_1_Umagmean = Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow.mean()
Sonic_1_WDmean = Sonic_1_WindDirection_10min_20_west_turbulent_inflow.mean()
Sonic_1_u_std = np.std(Sonic_1_u_10min_20_west_turbulent_inflow)
Sonic_1_v_std = np.std(Sonic_1_v_10min_20_west_turbulent_inflow)
Sonic_1_w_std = np.std(Sonic_1_w_10min_20_west_turbulent_inflow)
Sonic_1_Iu = Sonic_1_u_std/Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow
Sonic_1_Iv = Sonic_1_v_std/Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow
Sonic_1_Iw = Sonic_1_w_std/Sonic_1_3DWindSpeed_10min_20_west_turbulent_inflow

Sonic_1_Tmean = Sonic_1_t_10min_20_west_turbulent_inflow.mean()

import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_10min_20_west_turbulent_inflow)
V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_10min_20_west_turbulent_inflow)
W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_10min_20_west_turbulent_inflow)
T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_t_10min_20_west_turbulent_inflow)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = 2.23/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);

fs = 50

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umagmean)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]


heights = [2.23,2.23,2.26] 
fs = 50

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umagmean)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std**2

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (west) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (west) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (west) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()



# Estimate normal force from pier bending moment at -40 deg
tilt = -40      # tilt angle (west side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)

import numpy as np
import math

index_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_neg40_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Windspeed_neg40_west_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Pier_bending_neg40_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Normal_force_neg40_west_U20 = Pier_bending_neg40_west_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg40_west_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_Drive_South_neg40_west_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_South_End_neg40_west_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Panel_defl_mid_neg40_west_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Panel_defl_quart_neg40_west_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Aero_center_Drive_North_west_U20 = Q_Drive_North_neg40_west_U20/Normal_force_neg40_west_U20 
Aero_center_Drive_South_west_U20 = Q_Drive_South_neg40_west_U20/Normal_force_neg40_west_U20 
Aero_center_South_End_west_U20 = Q_South_End_neg40_west_U20/Normal_force_neg40_west_U20 

Normal_force_north_neg40_west_U20 = Q_Drive_North_neg40_west_U20/(0.1*4.12)
Normal_force_south_neg40_west_U20 = Q_Drive_South_neg40_west_U20/(0.1*4.12)
Normal_force_south_end_neg40_west_U20 = Q_South_End_neg40_west_U20/(0.1*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg40_west_U20 = (1000*Normal_force_north_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_north)
Normal_force_A_south_coefficient_neg40_west_U20 = (1000*Normal_force_south_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_south)
Normal_force_A_south_end_coefficient_neg40_west_U20 = (1000*Normal_force_south_end_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_south_end)

Drag_coefficient_north_neg40_west_U20 = Normal_force_A_north_coefficient_neg40_west_U20*np.sin(np.radians(40))
Lift_coefficient_north_neg40_west_U20 = Normal_force_A_north_coefficient_neg40_west_U20*np.cos(np.radians(40))
Drag_coefficient_south_neg40_west_U20 = Normal_force_A_south_coefficient_neg40_west_U20*np.sin(np.radians(40))
Lift_coefficient_south_neg40_west_U20 = Normal_force_A_south_coefficient_neg40_west_U20*np.cos(np.radians(40))
Drag_coefficient_south_end_neg40_west_U20 = Normal_force_A_south_end_coefficient_neg40_west_U20*np.sin(np.radians(40))
Lift_coefficient_south_end_neg40_west_U20 = Normal_force_A_south_end_coefficient_neg40_west_U20*np.cos(np.radians(40))

Drag_coefficient_north_mean_neg40_west_U20 = np.mean(Drag_coefficient_north_neg40_west_U20)
Drag_coefficient_north_std_neg40_west_U20 = np.std(Drag_coefficient_north_neg40_west_U20)
Drag_coefficient_north_peak_neg40_west_U20 = Drag_coefficient_north_mean_neg40_west_U20+3*Drag_coefficient_north_std_neg40_west_U20*np.sign(Drag_coefficient_north_mean_neg40_west_U20)
Lift_coefficient_north_mean_neg40_west_U20 = np.mean(Lift_coefficient_north_neg40_west_U20)
Lift_coefficient_north_std_neg40_west_U20 = np.std(Lift_coefficient_north_neg40_west_U20)
Lift_coefficient_north_peak_neg40_west_U20 = Lift_coefficient_north_mean_neg40_west_U20+3*Lift_coefficient_north_std_neg40_west_U20*np.sign(Lift_coefficient_north_mean_neg40_west_U20)

Drag_coefficient_south_mean_neg40_west_U20 = np.mean(Drag_coefficient_south_neg40_west_U20)
Drag_coefficient_south_std_neg40_west_U20 = np.std(Drag_coefficient_south_neg40_west_U20)
Drag_coefficient_south_peak_neg40_west_U20 = Drag_coefficient_south_mean_neg40_west_U20+3*Drag_coefficient_south_std_neg40_west_U20*np.sign(Drag_coefficient_south_mean_neg40_west_U20)
Lift_coefficient_south_mean_neg40_west_U20 = np.mean(Lift_coefficient_south_neg40_west_U20)
Lift_coefficient_south_std_neg40_west_U20 = np.std(Lift_coefficient_south_neg40_west_U20)
Lift_coefficient_south_peak_neg40_west_U20 = Lift_coefficient_south_mean_neg40_west_U20+3*Lift_coefficient_south_std_neg40_west_U20*np.sign(Lift_coefficient_south_mean_neg40_west_U20)

Normal_force_coefficient_neg40_west_U20 = (1000*Normal_force_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2)
Normal_force_coefficient_mean_neg40_west_U20 = np.mean(Normal_force_coefficient_neg40_west_U20)
Normal_force_coefficient_std_neg40_west_U20 = np.std(Normal_force_coefficient_neg40_west_U20)
Normal_force_coefficient_max_neg40_west_U20 = np.max(Normal_force_coefficient_neg40_west_U20)
Normal_force_coefficient_min_neg40_west_U20 = np.min(Normal_force_coefficient_neg40_west_U20)

Torque_Drive_North_coefficient_neg40_west_U20 = (1000*Q_Drive_North_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg40_west_U20 = (1000*Q_Drive_South_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_south*4.12)
Torque_South_End_coefficient_neg40_west_U20 = (1000*Q_South_End_neg40_west_U20)/(0.5*1*(Windspeed_neg40_west_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg40_west_U20 = np.mean(Torque_Drive_North_coefficient_neg40_west_U20)
Torque_Drive_North_coefficient_std_neg40_west_U20 = np.std(Torque_Drive_North_coefficient_neg40_west_U20)
Torque_Drive_North_coefficient_peak_neg40_west_U20 = Torque_Drive_North_coefficient_mean_neg40_west_U20+3*Torque_Drive_North_coefficient_std_neg40_west_U20*np.sign(Torque_Drive_North_coefficient_mean_neg40_west_U20)

Torque_Drive_South_coefficient_mean_neg40_west_U20 = np.mean(Torque_Drive_South_coefficient_neg40_west_U20)
Torque_Drive_South_coefficient_std_neg40_west_U20 = np.std(Torque_Drive_South_coefficient_neg40_west_U20)
Torque_Drive_South_coefficient_peak_neg40_west_U20 = Torque_Drive_South_coefficient_mean_neg40_west_U20+3*Torque_Drive_South_coefficient_std_neg40_west_U20*np.sign(Torque_Drive_South_coefficient_mean_neg40_west_U20)

Panel_defl_mid_mean_neg40_west_U20 = np.mean(Panel_defl_mid_neg40_west_U20)
Panel_defl_mid_std_neg40_west_U20 = np.std(Panel_defl_mid_neg40_west_U20)
Panel_defl_mid_peak_neg40_west_U20 = Panel_defl_mid_mean_neg40_west_U20+3*Panel_defl_mid_std_neg40_west_U20*np.sign(Panel_defl_mid_mean_neg40_west_U20)

Panel_defl_quart_mean_neg40_west_U20 = np.mean(Panel_defl_quart_neg40_west_U20)
Panel_defl_quart_std_neg40_west_U20 = np.std(Panel_defl_quart_neg40_west_U20)
Panel_defl_quart_peak_neg40_west_U20 = Panel_defl_quart_mean_neg40_west_U20+3*Panel_defl_quart_std_neg40_west_U20*np.sign(Panel_defl_quart_mean_neg40_west_U20)

#date_string = "2023-10-26 14:30:00"
#format_string = "%Y-%m-%d %H:%M:%S"
#datetime_object = datetime.strptime(date_string, format_string)


index_neg40_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5))[1]

index_neg40_west_U20_max_Q_Drive_North = index_neg40_west_U20[np.argmax(Q_Drive_North_neg40_west_U20)]
index_neg40_west_U20_max_panel_defl_mid = index_neg40_west_U20[np.argmin(Panel_defl_mid_neg40_west_U20)]

index_10min_neg40_west_U20_max_Q_Drive_North = index_neg40_west_U20_max_Q_Drive_North // 30000
index_10min_neg40_west_U20_max_panel_defl_mid = index_neg40_west_U20_max_panel_defl_mid // 30000

time_series_start_10min_neg40_west_U20_max_Q_Drive_North = time_index_datetime[index_10min_neg40_west_U20_max_Q_Drive_North]
time_series_start_10min_neg40_west_U20_max_panel_defl_mid = time_index_datetime[index_10min_neg40_west_U20_max_panel_defl_mid]

from datetime import datetime
import time
from datetime import datetime, timedelta

time_series_10min_neg40_west_U20_max_Q_Drive_North = pd.date_range(
    start=time_series_start_10min_neg40_west_U20_max_Q_Drive_North,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

time_series_10min_neg40_west_U20_max_panel_defl_mid = pd.date_range(
    start=time_series_start_10min_neg40_west_U20_max_panel_defl_mid,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Drag_force = Q_Drive_North*np.sin(np.radians(40))/(0.1*4.12)
Lift_force = -1*Q_Drive_North*np.cos(np.radians(40))/(0.1*4.12)

from datetime import datetime
import time
from datetime import datetime, timedelta
import scipy as sp
import scipy.signal
import scipy.signal as signal

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

heights = [2.23,2.23,2.26] 
fs = 50

time_start_10min_neg40_west_U20_max_Q_Drive_North = time_series_start_10min_neg40_west_U20_max_Q_Drive_North.timestamp()
time_end_10min_neg40_west_U20_max_Q_Drive_North = time_start_10min_neg40_west_U20_max_Q_Drive_North + (10*60)
time_10min_neg40_west_U20_max_Q_Drive_North = np.linspace(time_start_10min_neg40_west_U20_max_Q_Drive_North,time_end_10min_neg40_west_U20_max_Q_Drive_North,30000)
time_series_10min_neg40_west_U20_max_Q_Drive_North = [datetime.fromtimestamp(ts) for ts in time_10min_neg40_west_U20_max_Q_Drive_North]

Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_u[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_v[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_w[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_Temperature[index_10min_neg40_west_U20_max_Q_Drive_North,:]

Sonic_1_3DWindSpeed_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_3DWindSpeed[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Sonic_1_WindDirection_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_WindDirection[index_10min_neg40_west_U20_max_Q_Drive_North,:]

Q_Drive_North_10min_neg40_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Panel_defl_mid_10min_neg40_west_U20_max_Q_Drive_North = Panel_defl_mid[index_10min_neg40_west_U20_max_Q_Drive_North,:]

AccNW_X_10min_neg40_west_U20_max_Q_Drive_North = AccNW_X[index_10min_neg40_west_U20_max_Q_Drive_North,:]
AccNW_Y_10min_neg40_west_U20_max_Q_Drive_North = AccNW_Y[index_10min_neg40_west_U20_max_Q_Drive_North,:]
AccNE_X_10min_neg40_west__U20_max_Q_Drive_North = AccNE_X[index_10min_neg40_west_U20_max_Q_Drive_North,:]
AccNE_Y_10min_neg40_west_U20_max_Q_Drive_North = AccNE_Y[index_10min_neg40_west_U20_max_Q_Drive_North,:]

Drag_force_10min_neg40_west_U20_max_Q_Drive_North = Drag_force[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Lift_force_10min_neg40_west_U20_max_Q_Drive_North = Lift_force[index_10min_neg40_west_U20_max_Q_Drive_North,:]

Tracker_angle_drive_10min_neg40_west_U20_max_Q_Drive_North = Tracker_angle_drive[index_10min_neg40_west_U20_max_Q_Drive_North,:]
Drag_force_tracker_angle_10min_neg40_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_neg40_west_U20_max_Q_Drive_North,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg40_west_U20_max_Q_Drive_North)))/(0.1*4.12)
Lift_force_tracker_angle_10min_neg40_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_neg40_west_U20_max_Q_Drive_North,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg40_west_U20_max_Q_Drive_North)))/(0.1*4.12)

# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)',]

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[2]: Sonic_1_WindDirection_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[3]: Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[4]: Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[5]: Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[6]: Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[7]: Tracker_angle_drive_10min_neg40_west_U20_max_Q_Drive_North,    
    column_names[8]: Q_Drive_North_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[9]: Panel_defl_mid_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[10]: Drag_force_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[11]: Lift_force_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[12]: Drag_force_tracker_angle_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[13]: Lift_force_tracker_angle_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[14]: AccNW_X_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[15]: AccNW_Y_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[16]: AccNE_X_10min_neg40_west_U20_max_Q_Drive_North,
    column_names[17]: AccNE_Y_10min_neg40_west_U20_max_Q_Drive_North,
}

DuraMAT_tiltneg40deg_max_Q_Drive_North_10min_timeseries = pd.DataFrame(data)
DuraMAT_tiltneg40deg_max_Q_Drive_North_10min_timeseries.to_csv('DuraMAT_tiltneg40deg_max_Q_Drive_North_10min_timeseries.csv', index=False)


time_start_10min_neg40_west_U20_max_panel_defl_mid = time_series_start_10min_neg40_west_U20_max_panel_defl_mid.timestamp()
time_end_10min_neg40_west_U20_max_panel_defl_mid = time_start_10min_neg40_west_U20_max_panel_defl_mid + (10*60)
time_10min_neg40_west_U20_max_panel_defl_mid = np.linspace(time_start_10min_neg40_west_U20_max_panel_defl_mid,time_end_10min_neg40_west_U20_max_panel_defl_mid,30000)
time_series_10min_neg40_west_U20_max_panel_defl_mid = [datetime.fromtimestamp(ts) for ts in time_10min_neg40_west_U20_max_panel_defl_mid]

Sonic_1_u_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_u[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Sonic_1_v_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_v[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Sonic_1_w_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_w[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Sonic_1_t_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_Temperature[index_10min_neg40_west_U20_max_panel_defl_mid,:]

Sonic_1_3DWindSpeed_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_3DWindSpeed[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Sonic_1_WindDirection_10min_neg40_west_U20_max_panel_defl_mid = Sonic_1_WindDirection[index_10min_neg40_west_U20_max_panel_defl_mid,:]

Q_Drive_North_10min_neg40_west_U20_max_panel_defl_mid = Q_Drive_North[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Panel_defl_mid_10min_neg40_west_U20_max_panel_defl_mid = Panel_defl_mid[index_10min_neg40_west_U20_max_panel_defl_mid,:]

AccNW_X_10min_neg40_west_U20_max_panel_defl_mid = AccNW_X[index_10min_neg40_west_U20_max_panel_defl_mid,:]
AccNW_Y_10min_neg40_west_U20_max_panel_defl_mid = AccNW_Y[index_10min_neg40_west_U20_max_panel_defl_mid,:]
AccNE_X_10min_neg40_west__U20_max_panel_defl_mid = AccNE_X[index_10min_neg40_west_U20_max_panel_defl_mid,:]
AccNE_Y_10min_neg40_west_U20_max_panel_defl_mid = AccNE_Y[index_10min_neg40_west_U20_max_panel_defl_mid,:]

Drag_force_10min_neg40_west_U20_max_panel_defl_mid = Drag_force[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Lift_force_10min_neg40_west_U20_max_panel_defl_mid = Lift_force[index_10min_neg40_west_U20_max_panel_defl_mid,:]

Tracker_angle_drive_10min_neg40_west_U20_max_panel_defl_mid = Tracker_angle_drive[index_10min_neg40_west_U20_max_panel_defl_mid,:]
Drag_force_tracker_angle_10min_neg40_west_U20_max_panel_defl_mid = Q_Drive_North[index_10min_neg40_west_U20_max_panel_defl_mid,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg40_west_U20_max_panel_defl_mid)))/(0.1*4.12)
Lift_force_tracker_angle_10min_neg40_west_U20_max_panel_defl_mid = -1*Q_Drive_North[index_10min_neg40_west_U20_max_panel_defl_mid,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg40_west_U20_max_panel_defl_mid)))/(0.1*4.12)

# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)','AccNW X (g)','AccNW Y (g)','AccNE X (g)','AccNE Y (g)',]

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[2]: Sonic_1_WindDirection_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[3]: Sonic_1_u_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[4]: Sonic_1_v_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[5]: Sonic_1_w_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[6]: Sonic_1_t_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[7]: Tracker_angle_drive_10min_neg40_west_U20_max_panel_defl_mid,    
    column_names[8]: Q_Drive_North_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[9]: Panel_defl_mid_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[10]: Drag_force_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[11]: Lift_force_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[12]: Drag_force_tracker_angle_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[13]: Lift_force_tracker_angle_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[14]: AccNW_X_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[15]: AccNW_Y_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[16]: AccNE_X_10min_neg40_west_U20_max_panel_defl_mid,
    column_names[17]: AccNE_Y_10min_neg40_west_U20_max_panel_defl_mid,
}

DuraMAT_tiltneg40deg_max_panel_defl_mid_10min_timeseries = pd.DataFrame(data)
DuraMAT_tiltneg40deg_max_panel_defl_mid_10min_timeseries.to_csv('DuraMAT_tiltneg40deg_max_panel_defl_mid_10min_timeseries.csv', index=False)


import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North,alpha=0.5,label='u')
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North,alpha=0.5,label='v')
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North,alpha=0.5,label='w')
plt.ylabel('Wind speed (m/s)')
plt.title('Max drive torque (tilt = -40 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-40, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North,alpha=0.5,color='red',label='temperature')
ax2.set_ylabel('Temperature ($^\circ$C)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-10, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

Sonic_1_umag_10min_neg40_west_U20_max_Q_Drive_North = (Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North**2+Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North**2)**0.5;
Sonic_1_umagmean_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_umag_10min_neg40_west_U20_max_Q_Drive_North.mean()
Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North.mean()
Sonic_1_ustd_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North.std()
Sonic_1_Iu_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_ustd_10min_neg40_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Sonic_1_vmean_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North.mean()
Sonic_1_vstd_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North.std()
Sonic_1_Iv_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_vstd_10min_neg40_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Sonic_1_wmean_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North.mean()
Sonic_1_wstd_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North.std()
Sonic_1_Iw_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_wstd_10min_neg40_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Sonic_1_tmean_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North.mean()
Sonic_1_tstd_10min_neg40_west_U20_max_Q_Drive_North = Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North.std()

U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_u_10min_neg40_west_U20_max_Q_Drive_North)
U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) 
V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_v_10min_neg40_west_U20_max_Q_Drive_North)
V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) 
W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_w_10min_neg40_west_U20_max_Q_Drive_North)
W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) 
t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_t_10min_neg40_west_U20_max_Q_Drive_North)
t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) 

Sonic_1_uv_10min_neg40_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean()*V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean());
Sonic_1_vw_10min_neg40_west_U20_max_Q_Drive_North = (V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North).mean()-(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean());
Sonic_1_uw_10min_neg40_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean());
Sonic_1_wT_10min_neg40_west_U20_max_Q_Drive_North = (W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North).mean()-(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean()*t_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.mean());

utau_10min_neg40_west_U20_max_Q_Drive_North = (Sonic_1_uw_10min_neg40_west_U20_max_Q_Drive_North**2+Sonic_1_vw_10min_neg40_west_U20_max_Q_Drive_North**2)**(1/4) 
L_10min_neg40_west_U20_max_Q_Drive_North = -1*(utau_10min_neg40_west_U20_max_Q_Drive_North**3)/(0.4*(9.81/(Sonic_1_tmean_10min_neg40_west_U20_max_Q_Drive_North+273.15))*Sonic_1_wT_10min_neg40_west_U20_max_Q_Drive_North)
zL_10min_neg40_west_U20_max_Q_Drive_North = heights[0]/L_10min_neg40_west_U20_max_Q_Drive_North
Sonic_1_uprimewprime_10min_neg40_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)

autocorr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = np.correlate(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) * np.dot(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) + 1, len(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))
Y = (lags, autocorr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)
Lux_10min_neg40_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Lux_10min_neg40_west_U20_max_Q_Drive_North = Lux_10min_neg40_west_U20_max_Q_Drive_North[Lux_10min_neg40_west_U20_max_Q_Drive_North>0]

autocorrv_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = np.correlate(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrv_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) * np.dot(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsv = np.arange(-len(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) + 1, len(V_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsv, autocorrv_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)
Lvx_10min_neg40_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Lvx_10min_neg40_west_U20_max_Q_Drive_North = Lvx_10min_neg40_west_U20_max_Q_Drive_North[Lvx_10min_neg40_west_U20_max_Q_Drive_North>0]

autocorrw_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = np.correlate(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrw_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) * np.dot(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsw = np.arange(-len(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()) + 1, len(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsw, autocorrw_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)
Lwx_10min_neg40_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North)
Lwx_10min_neg40_west_U20_max_Q_Drive_North = Lwx_10min_neg40_west_U20_max_Q_Drive_North[Lwx_10min_neg40_west_U20_max_Q_Drive_North>0]

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

overlap = 0
nblock = len(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)
win = np.hamming(math.floor(nblock/10))

f_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North, Pxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = welch(U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = f_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North
nPxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = (f_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*Pxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)/Sonic_1_ustd_10min_neg40_west_U20_max_Q_Drive_North**2            
      
f_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North, Pxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = welch(W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = f_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_neg40_west_U20_max_Q_Drive_North
nPxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = (f_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North*Pxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)/Sonic_1_wstd_10min_neg40_west_U20_max_Q_Drive_North**2
             
# Smooth high frequency region

index_highfreq_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = list(np.where([abs(nf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = nPxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[index_highfreq_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)]
nPxxf_smooth_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North,200)
nPxxf_mod_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = [nPxxf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0:index_highfreq_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North]

index_highfreq_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = list(np.where([abs(nf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = nPxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[index_highfreq_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North)]
nPxxf_smooth_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North,200)
nPxxf_mod_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North = [nPxxf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0:index_highfreq_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North]

    plt.figure()
    plt.subplot(1, 2, 1)
    plt.loglog(abs(nf_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_U_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[1], label='2.23m')                    
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_u/\sigma_u$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()
    
    plt.subplot(1, 2, 2)
    plt.loglog(abs(nf_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_W_corr_Sonic_1_10min_neg40_west_U20_max_Q_Drive_North[1], label='2.23m')                   
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_w/\sigma_w$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()



import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Drag_force[index_10min_neg40_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max drive torque (tilt = -40 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 30)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Lift_force[index_10min_neg40_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 30)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Q_Drive_North[index_10min_neg40_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max drive torque (tilt = -40 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Panel_defl_mid[index_10min_neg40_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-20, 0)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Drag_force[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max panel deflection (tilt = -40 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 30)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Lift_force[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 30)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Q_Drive_North[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max panel deflection (tilt = -40 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Panel_defl_mid[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-20, 0)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_Q_Drive_North,Tracker_angle_drive[index_10min_neg40_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Drag force west')
plt.ylabel('Tilt angle (deg)')
plt.title('Max drive torque (tilt = -40 deg)')


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Tilt angle (deg)')
plt.title('Max panel deflection (tilt = -40 deg)')



fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg40_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_neg40_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')



# Double integral acceleration to displacement

time_20Hz_loads = np.linspace(0,len(loads_20Hz_20241028_2030_2100_stow)/20,len(loads_20Hz_20241028_2030_2100_stow))

loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend = signal.detrend(loads_20Hz_20241028_2030_2100_stow.H1_Support_Frame_Accel_1_X_processed,type='constant')
int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend = cumtrapz(loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend,time_20Hz_loads,initial=0)
int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend2 = signal.detrend(int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend,type='constant')
W = signal.windows.tukey(len(loads_20Hz_20241028_2030_2100_stow), alpha=0, sym=True)
int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend3 = W*int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend2

int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend4 = signal.detrend(int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend2,type='constant')
int_int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend5 = cumtrapz(int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend,time_20Hz_loads,initial=0)
int_int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend6 = signal.detrend(int_int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend5,type='constant')
W = signal.windows.tukey(len(loads_20Hz_20241028_2030_2100_stow), alpha=0, sym=True)
int_int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend7 = W*int_int_loads_20Hz_20241028_2030_2100_stow_H1_Support_Frame_Accel_1_X_processed_detrend6



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_neg40_west_U20,label='Pier bending U20')
plt.plot(Normal_force_neg40_west_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_neg40_west_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Pier_bending_neg40_west_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_neg40_west_U20))/len(Pier_bending_neg40_west_U20), density=False,alpha=0.5,label='Pier bending U20 west')
plt.hist(Normal_force_neg40_west_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Q_Drive_North_neg40_west_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_west_U20))/len(Q_Drive_North_neg40_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Normal_force_neg40_west_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg40_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_west_U20))/len(Q_Drive_North_neg40_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Q_Drive_South_neg40_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg40_west_U20))/len(Q_Drive_South_neg40_west_U20), density=False,alpha=0.3,label='Drive south U20 west')
plt.hist(Q_South_End_neg40_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_neg40_west_U20))/len(Q_South_End_neg40_west_U20), density=False,alpha=0.3,label='South end U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_A_coefficient_neg40_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-1,-0.5,0,0.5,1])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Torque_Drive_North_coefficient_neg40_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Drive north U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-1,-0.5,0,0.5,1])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_coefficient_neg40_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()


index_northwest_U20 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_neg40_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Windspeed_neg40_northwest_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Pier_bending_neg40_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Normal_force_neg40_northwest_U20 = Pier_bending_neg40_northwest_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg40_northwest_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_Drive_South_neg40_northwest_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_South_End_neg40_northwest_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Panel_defl_mid_neg40_northwest_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Panel_defl_quart_neg40_northwest_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Normal_force_north_neg40_northwest_U20 = Q_Drive_North_neg40_northwest_U20/(0.1*4.12)
Normal_force_south_neg40_northwest_U20 = Q_Drive_South_neg40_northwest_U20/(0.1*4.12)
Normal_force_south_end_neg40_northwest_U20 = Q_South_End_neg40_northwest_U20/(0.1*4.12)

Aero_center_Drive_North_northwest_U20 = Q_Drive_North_neg40_northwest_U20/Normal_force_neg40_northwest_U20 
Aero_center_Drive_South_northwest_U20 = Q_Drive_South_neg40_northwest_U20/Normal_force_neg40_northwest_U20 
Aero_center_South_End_northwest_U20 = Q_South_End_neg40_northwest_U20/Normal_force_neg40_northwest_U20 

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg40_northwest_U20 = (1000*Normal_force_north_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_north)
Normal_force_A_south_coefficient_neg40_northwest_U20 = (1000*Normal_force_south_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_south)
Normal_force_A_south_end_coefficient_neg40_northwest_U20 = (1000*Normal_force_south_end_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_south_end)

Drag_coefficient_north_neg40_northwest_U20 = Normal_force_A_north_coefficient_neg40_northwest_U20*np.sin(np.radians(40))
Lift_coefficient_north_neg40_northwest_U20 = Normal_force_A_north_coefficient_neg40_northwest_U20*np.cos(np.radians(40))
Drag_coefficient_south_neg40_northwest_U20 = Normal_force_A_south_coefficient_neg40_northwest_U20*np.sin(np.radians(40))
Lift_coefficient_south_neg40_northwest_U20 = Normal_force_A_south_coefficient_neg40_northwest_U20*np.cos(np.radians(40))
Drag_coefficient_south_end_neg40_northwest_U20 = Normal_force_A_south_end_coefficient_neg40_northwest_U20*np.sin(np.radians(40))
Lift_coefficient_south_end_neg40_northwest_U20 = Normal_force_A_south_end_coefficient_neg40_northwest_U20*np.cos(np.radians(40))

Drag_coefficient_north_mean_neg40_northwest_U20 = np.mean(Drag_coefficient_north_neg40_northwest_U20)
Drag_coefficient_north_std_neg40_northwest_U20 = np.std(Drag_coefficient_north_neg40_northwest_U20)
Drag_coefficient_north_peak_neg40_northwest_U20 = Drag_coefficient_north_mean_neg40_northwest_U20+3*Drag_coefficient_north_std_neg40_northwest_U20*np.sign(Drag_coefficient_north_mean_neg40_northwest_U20)
Lift_coefficient_north_mean_neg40_northwest_U20 = np.mean(Lift_coefficient_north_neg40_northwest_U20)
Lift_coefficient_north_std_neg40_northwest_U20 = np.std(Lift_coefficient_north_neg40_northwest_U20)
Lift_coefficient_north_peak_neg40_northwest_U20 = Lift_coefficient_north_mean_neg40_northwest_U20+3*Lift_coefficient_north_std_neg40_northwest_U20*np.sign(Lift_coefficient_north_mean_neg40_northwest_U20)

Drag_coefficient_south_mean_neg40_northwest_U20 = np.mean(Drag_coefficient_south_neg40_northwest_U20)
Drag_coefficient_south_std_neg40_northwest_U20 = np.std(Drag_coefficient_south_neg40_northwest_U20)
Drag_coefficient_south_peak_neg40_northwest_U20 = Drag_coefficient_south_mean_neg40_northwest_U20+3*Drag_coefficient_south_std_neg40_northwest_U20*np.sign(Drag_coefficient_south_mean_neg40_northwest_U20)
Lift_coefficient_south_mean_neg40_northwest_U20 = np.mean(Lift_coefficient_south_neg40_northwest_U20)
Lift_coefficient_south_std_neg40_northwest_U20 = np.std(Lift_coefficient_south_neg40_northwest_U20)
Lift_coefficient_south_peak_neg40_northwest_U20 = Lift_coefficient_south_mean_neg40_northwest_U20+3*Lift_coefficient_south_std_neg40_northwest_U20*np.sign(Lift_coefficient_south_mean_neg40_northwest_U20)

Normal_force_coefficient_neg40_northwest_U20 = (1000*Normal_force_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2)
Normal_force_coefficient_mean_neg40_northwest_U20 = np.mean(Normal_force_coefficient_neg40_northwest_U20)
Normal_force_coefficient_std_neg40_northwest_U20 = np.std(Normal_force_coefficient_neg40_northwest_U20)
Normal_force_coefficient_max_neg40_northwest_U20 = np.max(Normal_force_coefficient_neg40_northwest_U20)
Normal_force_coefficient_min_neg40_northwest_U20 = np.min(Normal_force_coefficient_neg40_northwest_U20)

Torque_Drive_North_coefficient_neg40_northwest_U20 = (1000*Q_Drive_North_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg40_northwest_U20 = (1000*Q_Drive_South_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_south*4.12)
Torque_South_End_coefficient_neg40_northwest_U20 = (1000*Q_South_End_neg40_northwest_U20)/(0.5*1*(Windspeed_neg40_northwest_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg40_northwest_U20 = np.mean(Torque_Drive_North_coefficient_neg40_northwest_U20)
Torque_Drive_North_coefficient_std_neg40_northwest_U20 = np.std(Torque_Drive_North_coefficient_neg40_northwest_U20)
Torque_Drive_North_coefficient_peak_neg40_northwest_U20 = Torque_Drive_North_coefficient_mean_neg40_northwest_U20+3*Torque_Drive_North_coefficient_std_neg40_northwest_U20*np.sign(Torque_Drive_North_coefficient_mean_neg40_northwest_U20)

Torque_Drive_South_coefficient_mean_neg40_northwest_U20 = np.mean(Torque_Drive_South_coefficient_neg40_northwest_U20)
Torque_Drive_South_coefficient_std_neg40_northwest_U20 = np.std(Torque_Drive_South_coefficient_neg40_northwest_U20)
Torque_Drive_South_coefficient_peak_neg40_northwest_U20 = Torque_Drive_South_coefficient_mean_neg40_northwest_U20+3*Torque_Drive_South_coefficient_std_neg40_northwest_U20*np.sign(Torque_Drive_South_coefficient_mean_neg40_northwest_U20)

Panel_defl_mid_mean_neg40_northwest_U20 = np.mean(Panel_defl_mid_neg40_northwest_U20)
Panel_defl_mid_std_neg40_northwest_U20 = np.std(Panel_defl_mid_neg40_northwest_U20)
Panel_defl_mid_peak_neg40_northwest_U20 = Panel_defl_mid_mean_neg40_northwest_U20+3*Panel_defl_mid_std_neg40_northwest_U20*np.sign(Panel_defl_mid_mean_neg40_northwest_U20)

Panel_defl_quart_mean_neg40_northwest_U20 = np.mean(Panel_defl_quart_neg40_northwest_U20)
Panel_defl_quart_std_neg40_northwest_U20 = np.std(Panel_defl_quart_neg40_northwest_U20)
Panel_defl_quart_peak_neg40_northwest_U20 = Panel_defl_quart_mean_neg40_northwest_U20+3*Panel_defl_quart_std_neg40_northwest_U20*np.sign(Panel_defl_quart_mean_neg40_northwest_U20)



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_neg40_northwest_U20,label='Pier bending U20')
plt.plot(Normal_force_neg40_northwest_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_neg40_northwest_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    


plt.figure()
plt.hist(Pier_bending_neg40_northwest_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_neg40_northwest_U20))/len(Pier_bending_neg40_northwest_U20), density=False,alpha=0.5,label='Pier bending U20 northwest')
plt.hist(Normal_force_neg40_northwest_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg40_northwest_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_northwest_U20))/len(Q_Drive_North_neg40_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Normal_force_neg40_northwest_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg40_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_northwest_U20))/len(Q_Drive_North_neg40_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Q_Drive_South_neg40_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg40_northwest_U20))/len(Q_Drive_South_neg40_northwest_U20), density=False,alpha=0.3,label='Drive south U20 northwest')
plt.hist(Q_South_End_neg40_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_neg40_northwest_U20))/len(Q_South_End_neg40_northwest_U20), density=False,alpha=0.3,label='South end U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_A_coefficient_neg40_west_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
plt.hist(Normal_force_A_coefficient_neg40_northwest_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,0,0.5,1,1.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_neg40_west_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='Drive north U20 west')
plt.hist(Torque_Drive_North_coefficient_neg40_northwest_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='Drive north U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,-0.25,0,0.25,0.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_coefficient_neg40_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()


index_north_U10 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]
Pier_bending_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]

Tracker_angle_neg40_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Windspeed_neg40_north_U10 = Sonic_1_3DWindSpeed_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Pier_bending_neg40_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Normal_force_neg40_north_U10 = Pier_bending_neg40_north_U10/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg40_north_U10 = Q_Drive_North_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_Drive_South_neg40_north_U10 = Q_Drive_South_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Q_South_End_neg40_north_U10 = Q_South_End_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Panel_defl_mid_neg40_north_U10 = Panel_defl_mid_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]
Panel_defl_quart_neg40_north_U10 = Panel_defl_quart_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -37.5) & (Tracker_angle_drive_vector > -42.5)]

Normal_force_north_neg40_north_U10 = Q_Drive_North_neg40_north_U10/(0.1*4.12)
Normal_force_south_neg40_north_U10 = Q_Drive_South_neg40_north_U10/(0.1*4.12)
Normal_force_south_end_neg40_north_U10 = Q_South_End_neg40_north_U10/(0.1*4.12)

Aero_center_Drive_North_north_U10 = Q_Drive_North_neg40_north_U10/Normal_force_neg40_north_U10 
Aero_center_Drive_South_north_U10 = Q_Drive_South_neg40_north_U10/Normal_force_neg40_north_U10 
Aero_center_South_End_north_U10 = Q_South_End_neg40_north_U10/Normal_force_neg40_north_U10 

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg40_north_U10 = (1000*Normal_force_north_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_north)
Normal_force_A_south_coefficient_neg40_north_U10 = (1000*Normal_force_south_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_south)
Normal_force_A_south_end_coefficient_neg40_north_U10 = (1000*Normal_force_south_end_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_south_end)

Drag_coefficient_north_neg40_north_U10 = Normal_force_A_north_coefficient_neg40_north_U10*np.sin(np.radians(40))
Lift_coefficient_north_neg40_north_U10 = Normal_force_A_north_coefficient_neg40_north_U10*np.cos(np.radians(40))
Drag_coefficient_south_neg40_north_U10 = Normal_force_A_south_coefficient_neg40_north_U10*np.sin(np.radians(40))
Lift_coefficient_south_neg40_north_U10 = Normal_force_A_south_coefficient_neg40_north_U10*np.cos(np.radians(40))
Drag_coefficient_south_end_neg40_north_U10 = Normal_force_A_south_end_coefficient_neg40_north_U10*np.sin(np.radians(40))
Lift_coefficient_south_end_neg40_north_U10 = Normal_force_A_south_end_coefficient_neg40_north_U10*np.cos(np.radians(40))

Drag_coefficient_north_mean_neg40_north_U10 = np.mean(Drag_coefficient_north_neg40_north_U10)
Drag_coefficient_north_std_neg40_north_U10 = np.std(Drag_coefficient_north_neg40_north_U10)
Drag_coefficient_north_peak_neg40_north_U10 = Drag_coefficient_north_mean_neg40_north_U10+3*Drag_coefficient_north_std_neg40_north_U10*np.sign(Drag_coefficient_north_mean_neg40_north_U10)
Lift_coefficient_north_mean_neg40_north_U10 = np.mean(Lift_coefficient_north_neg40_north_U10)
Lift_coefficient_north_std_neg40_north_U10 = np.std(Lift_coefficient_north_neg40_north_U10)
Lift_coefficient_north_peak_neg40_north_U10 = Lift_coefficient_north_mean_neg40_north_U10+3*Lift_coefficient_north_std_neg40_north_U10*np.sign(Lift_coefficient_north_mean_neg40_north_U10)

Drag_coefficient_south_mean_neg40_north_U10 = np.mean(Drag_coefficient_south_neg40_north_U10)
Drag_coefficient_south_std_neg40_north_U10 = np.std(Drag_coefficient_south_neg40_north_U10)
Drag_coefficient_south_peak_neg40_north_U10 = Drag_coefficient_south_mean_neg40_north_U10+3*Drag_coefficient_south_std_neg40_north_U10*np.sign(Drag_coefficient_south_mean_neg40_north_U10)
Lift_coefficient_south_mean_neg40_north_U10 = np.mean(Lift_coefficient_south_neg40_north_U10)
Lift_coefficient_south_std_neg40_north_U10 = np.std(Lift_coefficient_south_neg40_north_U10)
Lift_coefficient_south_peak_neg40_north_U10 = Lift_coefficient_south_mean_neg40_north_U10+3*Lift_coefficient_south_std_neg40_north_U10*np.sign(Lift_coefficient_south_mean_neg40_north_U10)

Normal_force_coefficient_neg40_north_U10 = (1000*Normal_force_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2)
Normal_force_coefficient_mean_neg40_north_U10 = np.mean(Normal_force_coefficient_neg40_north_U10)
Normal_force_coefficient_std_neg40_north_U10 = np.std(Normal_force_coefficient_neg40_north_U10)
Normal_force_coefficient_max_neg40_north_U10 = np.max(Normal_force_coefficient_neg40_north_U10)
Normal_force_coefficient_min_neg40_north_U10 = np.min(Normal_force_coefficient_neg40_north_U10)

Torque_Drive_North_coefficient_neg40_north_U10 = (1000*Q_Drive_North_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg40_north_U10 = (1000*Q_Drive_South_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_south*4.12)
Torque_South_End_coefficient_neg40_north_U10 = (1000*Q_South_End_neg40_north_U10)/(0.5*1*(Windspeed_neg40_north_U10)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg40_north_U10 = np.mean(Torque_Drive_North_coefficient_neg40_north_U10)
Torque_Drive_North_coefficient_std_neg40_north_U10 = np.std(Torque_Drive_North_coefficient_neg40_north_U10)
Torque_Drive_North_coefficient_peak_neg40_north_U10 = Torque_Drive_North_coefficient_mean_neg40_north_U10+3*Torque_Drive_North_coefficient_std_neg40_north_U10*np.sign(Torque_Drive_North_coefficient_mean_neg40_north_U10)

Torque_Drive_South_coefficient_mean_neg40_north_U10 = np.mean(Torque_Drive_South_coefficient_neg40_north_U10)
Torque_Drive_South_coefficient_std_neg40_north_U10 = np.std(Torque_Drive_South_coefficient_neg40_north_U10)
Torque_Drive_South_coefficient_peak_neg40_north_U10 = Torque_Drive_South_coefficient_mean_neg40_north_U10+3*Torque_Drive_South_coefficient_std_neg40_north_U10*np.sign(Torque_Drive_South_coefficient_mean_neg40_north_U10)

Panel_defl_mid_mean_neg40_north_U10 = np.mean(Panel_defl_mid_neg40_north_U10)
Panel_defl_mid_std_neg40_north_U10 = np.std(Panel_defl_mid_neg40_north_U10)
Panel_defl_mid_peak_neg40_north_U10 = Panel_defl_mid_mean_neg40_north_U10+3*Panel_defl_mid_std_neg40_north_U10*np.sign(Panel_defl_mid_mean_neg40_north_U10)

Panel_defl_quart_mean_neg40_north_U10 = np.mean(Panel_defl_quart_neg40_north_U10)
Panel_defl_quart_std_neg40_north_U10 = np.std(Panel_defl_quart_neg40_north_U10)
Panel_defl_quart_peak_neg40_north_U10 = Panel_defl_quart_mean_neg40_north_U10+3*Panel_defl_quart_std_neg40_north_U10*np.sign(Panel_defl_quart_mean_neg40_north_U10)


plt.figure()
plt.hist(Pier_bending_neg40_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_neg40_north_U10))/len(Pier_bending_neg40_north_U10), density=False,alpha=0.5,label='Pier bending U10 north')
plt.hist(Normal_force_neg40_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg40_north_U10, bins=np.arange(-2, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_north_U10))/len(Q_Drive_North_neg40_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Normal_force_neg40_north_U10, bins=np.arange(-2, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg40_north_U10, bins=np.arange(-4, 4, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg40_north_U10))/len(Q_Drive_North_neg40_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Q_Drive_South_neg40_north_U10, bins=np.arange(-4, 4, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg40_north_U10))/len(Q_Drive_South_neg40_north_U10), density=False,alpha=0.3,label='Drive south U10 north')
plt.hist(Q_South_End_neg40_north_U10, bins=np.arange(-4, 4, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_neg40_north_U10))/len(Q_South_End_neg40_north_U10), density=False,alpha=0.3,label='South end U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-4,-2,0,2,4])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_neg40_west_U20, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg40_west_U20))/len(Panel_defl_mid_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_mid_neg40_northwest_U20, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg40_northwest_U20))/len(Panel_defl_mid_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_mid_neg40_north_U10, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg40_north_U10))/len(Panel_defl_mid_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection mid (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_quart_neg40_west_U20, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg40_west_U20))/len(Panel_defl_quart_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_quart_neg40_northwest_U20, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg40_northwest_U20))/len(Panel_defl_quart_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_quart_neg40_north_U10, bins=np.arange(-16, 16, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg40_north_U10))/len(Panel_defl_quart_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection quart (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_north_coefficient_neg40_west_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_north_coefficient_neg40_northwest_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_north_coefficient_neg40_north_U10, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('North net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([0,0.5,1,1.5,2,2.5])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_coefficient_neg40_west_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_coefficient_neg40_northwest_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_coefficient_neg40_north_U10, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-2.5,-2,-1.5,-1,-0.5,0])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_end_coefficient_neg40_west_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_end_coefficient_neg40_northwest_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_neg40_northwest_U20))/len(Normal_force_south_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_end_coefficient_neg40_north_U10, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_end_neg40_north_U10))/len(Normal_force_south_end_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South end net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-2.5,-2,-1.5,-1,-0.5,0])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_neg40_west_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_North_coefficient_neg40_northwest_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_North_coefficient_neg40_north_U10, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('North drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.1,0,0.1,0.2,0.3])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_South_coefficient_neg40_west_U20, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_South_coefficient_neg40_northwest_U20, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_South_coefficient_neg40_north_U10, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.3,-0.2,-0.1,0,0.1])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_South_End_coefficient_neg40_west_U20, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_west_U20))/len(Normal_force_neg40_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_South_End_coefficient_neg40_northwest_U20, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U20))/len(Normal_force_neg40_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_South_End_coefficient_neg40_north_U10, bins=np.arange(-0.3, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg40_north_U10))/len(Normal_force_neg40_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South end drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.3,-0.2,-0.1,0,0.1])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_coefficient_neg40_northwest_U10, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg40_northwest_U10))/len(Normal_force_neg40_northwest_U10), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()




# Estimate normal force from pier bending moment at 20 deg
tilt = 20      # tilt angle (west side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)

import numpy as np
import math

index_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_20_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Windspeed_20_west_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Pier_bending_20_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Normal_force_20_west_U20 = Pier_bending_20_west_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_20_west_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_Drive_South_20_west_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_South_End_20_west_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

Panel_defl_mid_20_west_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Panel_defl_quart_20_west_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

#time_index_20_west_U20 = time_index_datetime_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

Aero_center_Drive_North_west_U20 = Q_Drive_North_20_west_U20/Normal_force_20_west_U20 
Aero_center_Drive_South_west_U20 = Q_Drive_South_20_west_U20/Normal_force_20_west_U20 
Aero_center_South_End_west_U20 = Q_South_End_20_west_U20/Normal_force_20_west_U20 

Normal_force_north_20_west_U20 = Q_Drive_North_20_west_U20/(0.15*4.12)
Normal_force_south_20_west_U20 = Q_Drive_South_20_west_U20/(0.15*4.12)
Normal_force_south_end_20_west_U20 = Q_South_End_20_west_U20/(0.15*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_20_west_U20 = (1000*Normal_force_north_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_north)
Normal_force_A_south_coefficient_20_west_U20 = (1000*Normal_force_south_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_south)
Normal_force_A_south_end_coefficient_20_west_U20 = (1000*Normal_force_south_end_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_south_end)

Drag_coefficient_north_20_west_U20 = Normal_force_A_north_coefficient_20_west_U20*np.sin(np.radians(20))
Lift_coefficient_north_20_west_U20 = Normal_force_A_north_coefficient_20_west_U20*np.cos(np.radians(20))
Drag_coefficient_south_20_west_U20 = Normal_force_A_south_coefficient_20_west_U20*np.sin(np.radians(20))
Lift_coefficient_south_20_west_U20 = Normal_force_A_south_coefficient_20_west_U20*np.cos(np.radians(20))
Drag_coefficient_south_end_20_west_U20 = Normal_force_A_south_end_coefficient_20_west_U20*np.sin(np.radians(20))
Lift_coefficient_south_end_20_west_U20 = Normal_force_A_south_end_coefficient_20_west_U20*np.cos(np.radians(20))

Drag_coefficient_north_mean_20_west_U20 = np.mean(Drag_coefficient_north_20_west_U20)
Drag_coefficient_north_std_20_west_U20 = np.std(Drag_coefficient_north_20_west_U20)
Drag_coefficient_north_peak_20_west_U20 = Drag_coefficient_north_mean_20_west_U20+3*Drag_coefficient_north_std_20_west_U20*np.sign(Drag_coefficient_north_mean_20_west_U20)
Lift_coefficient_north_mean_20_west_U20 = np.mean(Lift_coefficient_north_20_west_U20)
Lift_coefficient_north_std_20_west_U20 = np.std(Lift_coefficient_north_20_west_U20)
Lift_coefficient_north_peak_20_west_U20 = Lift_coefficient_north_mean_20_west_U20+3*Lift_coefficient_north_std_20_west_U20*np.sign(Lift_coefficient_north_mean_20_west_U20)

Drag_coefficient_south_mean_20_west_U20 = np.mean(Drag_coefficient_south_20_west_U20)
Drag_coefficient_south_std_20_west_U20 = np.std(Drag_coefficient_south_20_west_U20)
Drag_coefficient_south_peak_20_west_U20 = Drag_coefficient_south_mean_20_west_U20+3*Drag_coefficient_south_std_20_west_U20*np.sign(Drag_coefficient_south_mean_20_west_U20)
Lift_coefficient_south_mean_20_west_U20 = np.mean(Lift_coefficient_south_20_west_U20)
Lift_coefficient_south_std_20_west_U20 = np.std(Lift_coefficient_south_20_west_U20)
Lift_coefficient_south_peak_20_west_U20 = Lift_coefficient_south_mean_20_west_U20+3*Lift_coefficient_south_std_20_west_U20*np.sign(Lift_coefficient_south_mean_20_west_U20)

Normal_force_coefficient_20_west_U20 = (1000*Normal_force_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2)
Normal_force_coefficient_mean_20_west_U20 = np.mean(Normal_force_coefficient_20_west_U20)
Normal_force_coefficient_std_20_west_U20 = np.std(Normal_force_coefficient_20_west_U20)
Normal_force_coefficient_max_20_west_U20 = np.max(Normal_force_coefficient_20_west_U20)
Normal_force_coefficient_min_20_west_U20 = np.min(Normal_force_coefficient_20_west_U20)

Torque_Drive_North_coefficient_20_west_U20 = (1000*Q_Drive_North_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_20_west_U20 = (1000*Q_Drive_South_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_south*4.12)
Torque_South_End_coefficient_20_west_U20 = (1000*Q_South_End_20_west_U20)/(0.5*1*(Windspeed_20_west_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_20_west_U20 = np.mean(Torque_Drive_North_coefficient_20_west_U20)
Torque_Drive_North_coefficient_std_20_west_U20 = np.std(Torque_Drive_North_coefficient_20_west_U20)
Torque_Drive_North_coefficient_peak_20_west_U20 = Torque_Drive_North_coefficient_mean_20_west_U20+3*Torque_Drive_North_coefficient_std_20_west_U20*np.sign(Torque_Drive_North_coefficient_mean_20_west_U20)

Torque_Drive_South_coefficient_mean_20_west_U20 = np.mean(Torque_Drive_South_coefficient_20_west_U20)
Torque_Drive_South_coefficient_std_20_west_U20 = np.std(Torque_Drive_South_coefficient_20_west_U20)
Torque_Drive_South_coefficient_peak_20_west_U20 = Torque_Drive_South_coefficient_mean_20_west_U20+3*Torque_Drive_South_coefficient_std_20_west_U20*np.sign(Torque_Drive_South_coefficient_mean_20_west_U20)

Panel_defl_mid_mean_20_west_U20 = np.mean(Panel_defl_mid_20_west_U20)
Panel_defl_mid_std_20_west_U20 = np.std(Panel_defl_mid_20_west_U20)
Panel_defl_mid_peak_20_west_U20 = Panel_defl_mid_mean_20_west_U20+3*Panel_defl_mid_std_20_west_U20*np.sign(Panel_defl_mid_mean_20_west_U20)

Panel_defl_quart_mean_20_west_U20 = np.mean(Panel_defl_quart_20_west_U20)
Panel_defl_quart_std_20_west_U20 = np.std(Panel_defl_quart_20_west_U20)
Panel_defl_quart_peak_20_west_U20 = Panel_defl_quart_mean_20_west_U20+3*Panel_defl_quart_std_20_west_U20*np.sign(Panel_defl_quart_mean_20_west_U20)


index_20_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5))[1]

index_20_west_U20_max_Q_Drive_North = index_20_west_U20[np.argmin(Q_Drive_North_20_west_U20)]
index_20_west_U20_max_panel_defl_mid = index_20_west_U20[np.argmax(Panel_defl_mid_20_west_U20)]

index_10min_20_west_U20_max_Q_Drive_North = index_20_west_U20_max_Q_Drive_North // 30000
index_10min_20_west_U20_max_panel_defl_mid = index_20_west_U20_max_panel_defl_mid // 30000

time_series_start_10min_20_west_U20_max_Q_Drive_North = time_index_datetime[index_10min_20_west_U20_max_Q_Drive_North]
time_series_start_10min_20_west_U20_max_panel_defl_mid = time_index_datetime[index_10min_20_west_U20_max_panel_defl_mid]

from datetime import datetime
import time
from datetime import datetime, timedelta

time_series_10min_20_west_U20_max_Q_Drive_North = pd.date_range(
    start=time_series_start_10min_20_west_U20_max_Q_Drive_North,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

time_series_10min_20_west_U20_max_panel_defl_mid = pd.date_range(
    start=time_series_start_10min_20_west_U20_max_panel_defl_mid,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Drag_force = -1*Q_Drive_North*np.sin(np.radians(20))/(0.15*4.12)
Lift_force = -1*Q_Drive_North*np.cos(np.radians(20))/(0.15*4.12)


from datetime import datetime
import time
from datetime import datetime, timedelta
import scipy as sp
import scipy.signal
import scipy.signal as signal

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

heights = [2.23,2.23,2.26] 
fs = 50

time_start_10min_20_west_U20_max_Q_Drive_North = time_series_start_10min_20_west_U20_max_Q_Drive_North.timestamp()
time_end_10min_20_west_U20_max_Q_Drive_North = time_start_10min_20_west_U20_max_Q_Drive_North + (10*60)
time_10min_20_west_U20_max_Q_Drive_North = np.linspace(time_start_10min_20_west_U20_max_Q_Drive_North,time_end_10min_20_west_U20_max_Q_Drive_North,30000)
time_series_10min_20_west_U20_max_Q_Drive_North = [datetime.fromtimestamp(ts) for ts in time_10min_20_west_U20_max_Q_Drive_North]

Sonic_1_u_10min_20_west_U20_max_Q_Drive_North = Sonic_1_u[index_10min_20_west_U20_max_Q_Drive_North,:]
Sonic_1_v_10min_20_west_U20_max_Q_Drive_North = Sonic_1_v[index_10min_20_west_U20_max_Q_Drive_North,:]
Sonic_1_w_10min_20_west_U20_max_Q_Drive_North = Sonic_1_w[index_10min_20_west_U20_max_Q_Drive_North,:]
Sonic_1_t_10min_20_west_U20_max_Q_Drive_North = Sonic_1_Temperature[index_10min_20_west_U20_max_Q_Drive_North,:]

Sonic_1_3DWindSpeed_10min_20_west_U20_max_Q_Drive_North = Sonic_1_3DWindSpeed[index_10min_20_west_U20_max_Q_Drive_North,:]
Sonic_1_WindDirection_10min_20_west_U20_max_Q_Drive_North = Sonic_1_WindDirection[index_10min_20_west_U20_max_Q_Drive_North,:]

Q_Drive_North_10min_20_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_20_west_U20_max_Q_Drive_North,:]
Panel_defl_mid_10min_20_west_U20_max_Q_Drive_North = Panel_defl_mid[index_10min_20_west_U20_max_Q_Drive_North,:]
Drag_force_10min_20_west_U20_max_Q_Drive_North = Drag_force[index_10min_20_west_U20_max_Q_Drive_North,:]
Lift_force_10min_20_west_U20_max_Q_Drive_North = Lift_force[index_10min_20_west_U20_max_Q_Drive_North,:]

Tracker_angle_drive_10min_20_west_U20_max_Q_Drive_North = Tracker_angle_drive[index_10min_20_west_U20_max_Q_Drive_North,:]
Drag_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_20_west_U20_max_Q_Drive_North,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_20_west_U20_max_Q_Drive_North)))/(0.15*4.12)
Lift_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_20_west_U20_max_Q_Drive_North,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_20_west_U20_max_Q_Drive_North)))/(0.15*4.12)

Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North = (Drag_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_U20_max_Q_Drive_North**2*A_north)
Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North = (Lift_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_U20_max_Q_Drive_North**2*A_north)
Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North = (Q_Drive_North_10min_20_west_U20_max_Q_Drive_North*1000)/(0.5*1*Sonic_1_3DWindSpeed_10min_20_west_U20_max_Q_Drive_North**2*A_north*4.12)

from scipy.stats import gumbel_r
from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt

loc, scale = gumbel_r.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
mu, sigma = norm.fit(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
plt.hist(abs(Drag_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North), bins=60, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=0.48, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=1.69, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,2]) 
plt.xticks([0,0.2,0.4,0.6,0.8,1,1.2,1.4,1.6,1.8,2]) 
plt.xlabel('Drag force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()

loc, scale = gumbel_r.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
mu, sigma = norm.fit(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
plt.hist(abs(Lift_force_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North), bins=60, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=1.03, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=3.625, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,5]) 
plt.xticks([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5]) 
plt.xlabel('Lift force coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


loc, scale = gumbel_r.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
mu, sigma = norm.fit(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North))
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
p = norm.pdf(x, mu, sigma)

plt.figure()
x = np.linspace(min(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), max(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North)), 100)
plt.hist(abs(Torque_coefficient_tracker_angle_10min_20_west_U20_max_Q_Drive_North), bins=60, density=True, alpha=0.6, label='DuraMAT (tilt = 20°)')
plt.plot(x, p, 'k', linewidth=1.5, linestyle='--', label='Gaussian PDF')
plt.plot(x, gumbel_r.pdf(x, loc, scale), label='Gumbel PDF')
plt.axvline(x=0.126, color='red', linestyle='--', linewidth=1.5,label='Mean WT (Aly 2013)')
plt.axvline(x=0.387, color='maroon', linestyle='--', linewidth=1.5,label='Peak WT (Aly 2013)')
plt.xlim([0,0.8]) 
plt.xticks([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]) 
plt.xlabel('Torque coefficient')
plt.ylabel('Probability density')
plt.legend()
plt.show()


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_20_west_U20_max_Q_Drive_North,
    column_names[1]: Sonic_1_3DWindSpeed_10min_20_west_U20_max_Q_Drive_North,
    column_names[2]: Sonic_1_WindDirection_10min_20_west_U20_max_Q_Drive_North,
    column_names[3]: Sonic_1_u_10min_20_west_U20_max_Q_Drive_North,
    column_names[4]: Sonic_1_v_10min_20_west_U20_max_Q_Drive_North,
    column_names[5]: Sonic_1_w_10min_20_west_U20_max_Q_Drive_North,
    column_names[6]: Sonic_1_t_10min_20_west_U20_max_Q_Drive_North,
    column_names[7]: Tracker_angle_drive_10min_20_west_U20_max_Q_Drive_North,    
    column_names[8]: Q_Drive_North_10min_20_west_U20_max_Q_Drive_North,
    column_names[9]: Panel_defl_mid_10min_20_west_U20_max_Q_Drive_North,
    column_names[10]: Drag_force_10min_20_west_U20_max_Q_Drive_North,
    column_names[11]: Lift_force_10min_20_west_U20_max_Q_Drive_North,
    column_names[12]: Drag_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North,
    column_names[13]: Lift_force_tracker_angle_10min_20_west_U20_max_Q_Drive_North,
}

DuraMAT_tilt20deg_max_Q_Drive_North_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt20deg_max_Q_Drive_North_10min_timeseries.to_csv('DuraMAT_tilt20deg_max_Q_Drive_North_10min_timeseries.csv', index=False)
            

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Sonic_1_u_10min_20_west_U20_max_Q_Drive_North,alpha=0.5,label='u')
ax1.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Sonic_1_v_10min_20_west_U20_max_Q_Drive_North,alpha=0.5,label='v')
ax1.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Sonic_1_w_10min_20_west_U20_max_Q_Drive_North,alpha=0.5,label='w')
plt.ylabel('Wind speed (m/s)')
plt.title('Max drive torque (tilt = 20 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Sonic_1_t_10min_20_west_U20_max_Q_Drive_North,alpha=0.5,color='red',label='temperature')
ax2.set_ylabel('Temperature ($^\circ$C)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-10, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

Sonic_1_umag_10min_20_west_U20_max_Q_Drive_North = (Sonic_1_u_10min_20_west_U20_max_Q_Drive_North**2+Sonic_1_v_10min_20_west_U20_max_Q_Drive_North**2)**0.5;
Sonic_1_umagmean_10min_20_west_U20_max_Q_Drive_North = Sonic_1_umag_10min_20_west_U20_max_Q_Drive_North.mean()
Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North = Sonic_1_u_10min_20_west_U20_max_Q_Drive_North.mean()
Sonic_1_ustd_10min_20_west_U20_max_Q_Drive_North = Sonic_1_u_10min_20_west_U20_max_Q_Drive_North.std()
Sonic_1_Iu_10min_20_west_U20_max_Q_Drive_North = Sonic_1_ustd_10min_20_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Sonic_1_vmean_10min_20_west_U20_max_Q_Drive_North = Sonic_1_v_10min_20_west_U20_max_Q_Drive_North.mean()
Sonic_1_vstd_10min_20_west_U20_max_Q_Drive_North = Sonic_1_v_10min_20_west_U20_max_Q_Drive_North.std()
Sonic_1_Iv_10min_20_west_U20_max_Q_Drive_North = Sonic_1_vstd_10min_20_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Sonic_1_wmean_10min_20_west_U20_max_Q_Drive_North = Sonic_1_w_10min_20_west_U20_max_Q_Drive_North.mean()
Sonic_1_wstd_10min_20_west_U20_max_Q_Drive_North = Sonic_1_w_10min_20_west_U20_max_Q_Drive_North.std()
Sonic_1_Iw_10min_20_west_U20_max_Q_Drive_North = Sonic_1_wstd_10min_20_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Sonic_1_tmean_10min_20_west_U20_max_Q_Drive_North = Sonic_1_t_10min_20_west_U20_max_Q_Drive_North.mean()
Sonic_1_tstd_10min_20_west_U20_max_Q_Drive_North = Sonic_1_t_10min_20_west_U20_max_Q_Drive_North.std()

U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_u_10min_20_west_U20_max_Q_Drive_North)
U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) 
V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_v_10min_20_west_U20_max_Q_Drive_North)
V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) 
W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_w_10min_20_west_U20_max_Q_Drive_North)
W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) 
t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_t_10min_20_west_U20_max_Q_Drive_North)
t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) 

Sonic_1_uv_10min_20_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean()*V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean());
Sonic_1_vw_10min_20_west_U20_max_Q_Drive_North = (V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North).mean()-(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean());
Sonic_1_uw_10min_20_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean());
Sonic_1_wT_10min_20_west_U20_max_Q_Drive_North = (W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North).mean()-(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean()*t_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.mean());

utau_10min_20_west_U20_max_Q_Drive_North = (Sonic_1_uw_10min_20_west_U20_max_Q_Drive_North**2+Sonic_1_vw_10min_20_west_U20_max_Q_Drive_North**2)**(1/4) 
L_10min_20_west_U20_max_Q_Drive_North = -1*(utau_10min_20_west_U20_max_Q_Drive_North**3)/(0.4*(9.81/(Sonic_1_tmean_10min_20_west_U20_max_Q_Drive_North+273.15))*Sonic_1_wT_10min_20_west_U20_max_Q_Drive_North)
zL_10min_20_west_U20_max_Q_Drive_North = heights[0]/L_10min_20_west_U20_max_Q_Drive_North
Sonic_1_uprimewprime_10min_20_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)

autocorr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = np.correlate(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorr_Sonic_1_10min_20_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) * np.dot(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) + 1, len(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))
Y = (lags, autocorr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)
Lux_10min_20_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Lux_10min_20_west_U20_max_Q_Drive_North = Lux_10min_20_west_U20_max_Q_Drive_North[Lux_10min_20_west_U20_max_Q_Drive_North>0]

autocorrv_Sonic_1_10min_20_west_U20_max_Q_Drive_North = np.correlate(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrv_Sonic_1_10min_20_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) * np.dot(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsv = np.arange(-len(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) + 1, len(V_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsv, autocorrv_Sonic_1_10min_20_west_U20_max_Q_Drive_North)
Lvx_10min_20_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Lvx_10min_20_west_U20_max_Q_Drive_North = Lvx_10min_20_west_U20_max_Q_Drive_North[Lvx_10min_20_west_U20_max_Q_Drive_North>0]

autocorrw_Sonic_1_10min_20_west_U20_max_Q_Drive_North = np.correlate(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrw_Sonic_1_10min_20_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) * np.dot(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsw = np.arange(-len(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()) + 1, len(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsw, autocorrw_Sonic_1_10min_20_west_U20_max_Q_Drive_North)
Lwx_10min_20_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North)
Lwx_10min_20_west_U20_max_Q_Drive_North = Lwx_10min_20_west_U20_max_Q_Drive_North[Lwx_10min_20_west_U20_max_Q_Drive_North>0]

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

overlap = 0
nblock = len(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)
win = np.hamming(math.floor(nblock/10))

f_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North, Pxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = welch(U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = f_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North
nPxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = (f_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*Pxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)/Sonic_1_ustd_10min_20_west_U20_max_Q_Drive_North**2            
      
f_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North, Pxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = welch(W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = f_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_20_west_U20_max_Q_Drive_North
nPxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = (f_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North*Pxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)/Sonic_1_wstd_10min_20_west_U20_max_Q_Drive_North**2
             
# Smooth high frequency region

index_highfreq_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = list(np.where([abs(nf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = nPxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[index_highfreq_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)]
nPxxf_smooth_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North,200)
nPxxf_mod_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = [nPxxf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0:index_highfreq_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North]

index_highfreq_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = list(np.where([abs(nf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = nPxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[index_highfreq_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North)]
nPxxf_smooth_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North,200)
nPxxf_mod_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North = [nPxxf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0:index_highfreq_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North]

    plt.figure()
    plt.subplot(1, 2, 1)
    plt.loglog(abs(nf_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_U_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[1], label='2.23m')                    
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_u/\sigma_u$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()
    
    plt.subplot(1, 2, 2)
    plt.loglog(abs(nf_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_W_corr_Sonic_1_10min_20_west_U20_max_Q_Drive_North[1], label='2.23m')                   
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_w/\sigma_w$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()





import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Drag_force[index_10min_20_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max drive torque (tilt = 20 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-20, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Lift_force[index_10min_20_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 60)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Q_Drive_North[index_10min_20_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max drive torque (tilt = 20 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-40, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_20_west_U20_max_Q_Drive_North,Panel_defl_mid[index_10min_20_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-20, 25)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_panel_defl_mid,Drag_force[index_10min_20_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max panel deflection (tilt = 20 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-20, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_20_west_U20_max_panel_defl_mid,Lift_force[index_10min_20_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 60)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_panel_defl_mid,Q_Drive_North[index_10min_20_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max panel deflection (tilt = 20 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-40, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_20_west_U20_max_panel_defl_mid,Panel_defl_mid[index_10min_20_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-20, 25)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_20_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_20_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Tilt angle (deg)')
plt.title('Max panel deflection (tilt = 20 deg)')



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_20_west_U20,label='Pier bending U20')
plt.plot(Normal_force_20_west_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_20_west_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Pier_bending_20_west_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_20_west_U20))/len(Pier_bending_20_west_U20), density=False,alpha=0.5,label='Pier bending U20 west')
plt.hist(Normal_force_20_west_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Q_Drive_North_20_west_U20, bins=np.arange(-30, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_west_U20))/len(Q_Drive_North_20_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Normal_force_20_west_U20, bins=np.arange(-30, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-30,-28,-26,-24,-22,-20,-18,-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_20_west_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_west_U20))/len(Q_Drive_North_20_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Q_Drive_South_20_west_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_20_west_U20))/len(Q_Drive_South_20_west_U20), density=False,alpha=0.3,label='Drive south U20 west')
plt.hist(Q_South_End_20_west_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_20_west_U20))/len(Q_South_End_20_west_U20), density=False,alpha=0.3,label='South end U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-20,-18,-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_A_coefficient_20_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-1,-0.5,0,0.5,1])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Torque_Drive_North_coefficient_20_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Drive north U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-1,-0.5,0,0.5,1])
plt.legend(loc='upper left',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_coefficient_20_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()



index_northwest_U20 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_20_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Windspeed_20_northwest_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Pier_bending_20_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Normal_force_20_northwest_U20 = Pier_bending_20_northwest_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_20_northwest_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_Drive_South_20_northwest_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_South_End_20_northwest_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

Panel_defl_mid_20_northwest_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Panel_defl_quart_20_northwest_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

Normal_force_north_20_northwest_U20 = Q_Drive_North_20_northwest_U20/(0.15*4.12)
Normal_force_south_20_northwest_U20 = Q_Drive_South_20_northwest_U20/(0.15*4.12)
Normal_force_south_end_20_northwest_U20 = Q_South_End_20_northwest_U20/(0.15*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_20_northwest_U20 = (1000*Normal_force_north_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_north)
Normal_force_A_south_coefficient_20_northwest_U20 = (1000*Normal_force_south_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_south)
Normal_force_A_south_end_coefficient_20_northwest_U20 = (1000*Normal_force_south_end_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_south_end)

Drag_coefficient_north_20_northwest_U20 = Normal_force_A_north_coefficient_20_northwest_U20*np.sin(np.radians(20))
Lift_coefficient_north_20_northwest_U20 = Normal_force_A_north_coefficient_20_northwest_U20*np.cos(np.radians(20))
Drag_coefficient_south_20_northwest_U20 = Normal_force_A_south_coefficient_20_northwest_U20*np.sin(np.radians(20))
Lift_coefficient_south_20_northwest_U20 = Normal_force_A_south_coefficient_20_northwest_U20*np.cos(np.radians(20))
Drag_coefficient_south_end_20_northwest_U20 = Normal_force_A_south_end_coefficient_20_northwest_U20*np.sin(np.radians(20))
Lift_coefficient_south_end_20_northwest_U20 = Normal_force_A_south_end_coefficient_20_northwest_U20*np.cos(np.radians(20))

Drag_coefficient_north_mean_20_northwest_U20 = np.mean(Drag_coefficient_north_20_northwest_U20)
Drag_coefficient_north_std_20_northwest_U20 = np.std(Drag_coefficient_north_20_northwest_U20)
Drag_coefficient_north_peak_20_northwest_U20 = Drag_coefficient_north_mean_20_northwest_U20+3*Drag_coefficient_north_std_20_northwest_U20*np.sign(Drag_coefficient_north_mean_20_northwest_U20)
Lift_coefficient_north_mean_20_northwest_U20 = np.mean(Lift_coefficient_north_20_northwest_U20)
Lift_coefficient_north_std_20_northwest_U20 = np.std(Lift_coefficient_north_20_northwest_U20)
Lift_coefficient_north_peak_20_northwest_U20 = Lift_coefficient_north_mean_20_northwest_U20+3*Lift_coefficient_north_std_20_northwest_U20*np.sign(Lift_coefficient_north_mean_20_northwest_U20)

Drag_coefficient_south_mean_20_northwest_U20 = np.mean(Drag_coefficient_south_20_northwest_U20)
Drag_coefficient_south_std_20_northwest_U20 = np.std(Drag_coefficient_south_20_northwest_U20)
Drag_coefficient_south_peak_20_northwest_U20 = Drag_coefficient_south_mean_20_northwest_U20+3*Drag_coefficient_south_std_20_northwest_U20*np.sign(Drag_coefficient_south_mean_20_northwest_U20)
Lift_coefficient_south_mean_20_northwest_U20 = np.mean(Lift_coefficient_south_20_northwest_U20)
Lift_coefficient_south_std_20_northwest_U20 = np.std(Lift_coefficient_south_20_northwest_U20)
Lift_coefficient_south_peak_20_northwest_U20 = Lift_coefficient_south_mean_20_northwest_U20+3*Lift_coefficient_south_std_20_northwest_U20*np.sign(Lift_coefficient_south_mean_20_northwest_U20)

Normal_force_coefficient_20_northwest_U20 = (1000*Normal_force_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2)
Normal_force_coefficient_mean_20_northwest_U20 = np.mean(Normal_force_coefficient_20_northwest_U20)
Normal_force_coefficient_std_20_northwest_U20 = np.std(Normal_force_coefficient_20_northwest_U20)
Normal_force_coefficient_max_20_northwest_U20 = np.max(Normal_force_coefficient_20_northwest_U20)
Normal_force_coefficient_min_20_northwest_U20 = np.min(Normal_force_coefficient_20_northwest_U20)

Torque_Drive_North_coefficient_20_northwest_U20 = (1000*Q_Drive_North_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_20_northwest_U20 = (1000*Q_Drive_South_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_south*4.12)
Torque_South_End_coefficient_20_northwest_U20 = (1000*Q_South_End_20_northwest_U20)/(0.5*1*(Windspeed_20_northwest_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_20_northwest_U20 = np.mean(Torque_Drive_North_coefficient_20_northwest_U20)
Torque_Drive_North_coefficient_std_20_northwest_U20 = np.std(Torque_Drive_North_coefficient_20_northwest_U20)
Torque_Drive_North_coefficient_peak_20_northwest_U20 = Torque_Drive_North_coefficient_mean_20_northwest_U20+3*Torque_Drive_North_coefficient_std_20_northwest_U20*np.sign(Torque_Drive_North_coefficient_mean_20_northwest_U20)

Torque_Drive_South_coefficient_mean_20_northwest_U20 = np.mean(Torque_Drive_South_coefficient_20_northwest_U20)
Torque_Drive_South_coefficient_std_20_northwest_U20 = np.std(Torque_Drive_South_coefficient_20_northwest_U20)
Torque_Drive_South_coefficient_peak_20_northwest_U20 = Torque_Drive_South_coefficient_mean_20_northwest_U20+3*Torque_Drive_South_coefficient_std_20_northwest_U20*np.sign(Torque_Drive_South_coefficient_mean_20_northwest_U20)

Panel_defl_mid_mean_20_northwest_U20 = np.mean(Panel_defl_mid_20_northwest_U20)
Panel_defl_mid_std_20_northwest_U20 = np.std(Panel_defl_mid_20_northwest_U20)
Panel_defl_mid_peak_20_northwest_U20 = Panel_defl_mid_mean_20_northwest_U20+3*Panel_defl_mid_std_20_northwest_U20*np.sign(Panel_defl_mid_mean_20_northwest_U20)

Panel_defl_quart_mean_20_northwest_U20 = np.mean(Panel_defl_quart_20_northwest_U20)
Panel_defl_quart_std_20_northwest_U20 = np.std(Panel_defl_quart_20_northwest_U20)
Panel_defl_quart_peak_20_northwest_U20 = Panel_defl_quart_mean_20_northwest_U20+3*Panel_defl_quart_std_20_northwest_U20*np.sign(Panel_defl_quart_mean_20_northwest_U20)



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_20_northwest_U20,label='Pier bending U20')
plt.plot(Normal_force_20_northwest_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_20_northwest_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    


plt.figure()
plt.hist(Pier_bending_20_northwest_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_20_northwest_U20))/len(Pier_bending_20_northwest_U20), density=False,alpha=0.5,label='Pier bending U20 northwest')
plt.hist(Normal_force_20_northwest_U20, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_20_northwest_U20, bins=np.arange(-30, 0, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_northwest_U20))/len(Q_Drive_North_20_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Normal_force_20_northwest_U20, bins=np.arange(-30, 0, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-30,-28,-26,-24,-22,-20,-18,-16,-14,-12,-10,-8,-6,-4,-2,0])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_20_northwest_U20, bins=np.arange(-16, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_northwest_U20))/len(Q_Drive_North_20_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Q_Drive_South_20_northwest_U20, bins=np.arange(-16, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_20_northwest_U20))/len(Q_Drive_South_20_northwest_U20), density=False,alpha=0.3,label='Drive south U20 northwest')
plt.hist(Q_South_End_20_northwest_U20, bins=np.arange(-16, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_20_northwest_U20))/len(Q_South_End_20_northwest_U20), density=False,alpha=0.3,label='South end U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.figure()
plt.hist(Normal_force_A_coefficient_20_west_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
plt.hist(Normal_force_A_coefficient_20_northwest_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,0,0.5,1,1.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_20_west_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='Drive north U20 west')
plt.hist(Torque_Drive_North_coefficient_20_northwest_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='Drive north U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,-0.25,0,0.25,0.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_coefficient_20_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()


index_north_U10 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]
Pier_bending_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]

Tracker_angle_20_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Windspeed_20_north_U10 = Sonic_1_3DWindSpeed_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Pier_bending_20_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Normal_force_20_north_U10 = Pier_bending_20_north_U10/(H*math.sin(math.radians(tilt)))

Q_Drive_North_20_north_U10 = Q_Drive_North_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_Drive_South_20_north_U10 = Q_Drive_South_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Q_South_End_20_north_U10 = Q_South_End_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

Panel_defl_mid_20_north_U10 = Panel_defl_mid_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]
Panel_defl_quart_20_north_U10 = Panel_defl_quart_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]

time_index_20_north_U10 = time_index_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 22.5) & (Tracker_angle_drive_vector > 17.5)]


Normal_force_north_20_north_U10 = Q_Drive_North_20_north_U10/(0.15*4.12)
Normal_force_south_20_north_U10 = Q_Drive_South_20_north_U10/(0.15*4.12)
Normal_force_south_end_20_north_U10 = Q_South_End_20_north_U10/(0.15*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_20_north_U10 = (1000*Normal_force_north_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_north)
Normal_force_A_south_coefficient_20_north_U10 = (1000*Normal_force_south_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_south)
Normal_force_A_south_end_coefficient_20_north_U10 = (1000*Normal_force_south_end_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_south_end)

Drag_coefficient_north_20_north_U10 = Normal_force_A_north_coefficient_20_north_U10*np.sin(np.radians(20))
Lift_coefficient_north_20_north_U10 = Normal_force_A_north_coefficient_20_north_U10*np.cos(np.radians(20))
Drag_coefficient_south_20_north_U10 = Normal_force_A_south_coefficient_20_north_U10*np.sin(np.radians(20))
Lift_coefficient_south_20_north_U10 = Normal_force_A_south_coefficient_20_north_U10*np.cos(np.radians(20))
Drag_coefficient_south_end_20_north_U10 = Normal_force_A_south_end_coefficient_20_north_U10*np.sin(np.radians(20))
Lift_coefficient_south_end_20_north_U10 = Normal_force_A_south_end_coefficient_20_north_U10*np.cos(np.radians(20))

Drag_coefficient_north_mean_20_north_U10 = np.mean(Drag_coefficient_north_20_north_U10)
Drag_coefficient_north_std_20_north_U10 = np.std(Drag_coefficient_north_20_north_U10)
Drag_coefficient_north_peak_20_north_U10 = Drag_coefficient_north_mean_20_north_U10+3*Drag_coefficient_north_std_20_north_U10*np.sign(Drag_coefficient_north_mean_20_north_U10)
Lift_coefficient_north_mean_20_north_U10 = np.mean(Lift_coefficient_north_20_north_U10)
Lift_coefficient_north_std_20_north_U10 = np.std(Lift_coefficient_north_20_north_U10)
Lift_coefficient_north_peak_20_north_U10 = Lift_coefficient_north_mean_20_north_U10+3*Lift_coefficient_north_std_20_north_U10*np.sign(Lift_coefficient_north_mean_20_north_U10)

Drag_coefficient_south_mean_20_north_U10 = np.mean(Drag_coefficient_south_20_north_U10)
Drag_coefficient_south_std_20_north_U10 = np.std(Drag_coefficient_south_20_north_U10)
Drag_coefficient_south_peak_20_north_U10 = Drag_coefficient_south_mean_20_north_U10+3*Drag_coefficient_south_std_20_north_U10*np.sign(Drag_coefficient_south_mean_20_north_U10)
Lift_coefficient_south_mean_20_north_U10 = np.mean(Lift_coefficient_south_20_north_U10)
Lift_coefficient_south_std_20_north_U10 = np.std(Lift_coefficient_south_20_north_U10)
Lift_coefficient_south_peak_20_north_U10 = Lift_coefficient_south_mean_20_north_U10+3*Lift_coefficient_south_std_20_north_U10*np.sign(Lift_coefficient_south_mean_20_north_U10)

Normal_force_coefficient_20_north_U10 = (1000*Normal_force_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2)
Normal_force_coefficient_mean_20_north_U10 = np.mean(Normal_force_coefficient_20_north_U10)
Normal_force_coefficient_std_20_north_U10 = np.std(Normal_force_coefficient_20_north_U10)
Normal_force_coefficient_max_20_north_U10 = np.max(Normal_force_coefficient_20_north_U10)
Normal_force_coefficient_min_20_north_U10 = np.min(Normal_force_coefficient_20_north_U10)

Torque_Drive_North_coefficient_20_north_U10 = (1000*Q_Drive_North_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_north*4.12)
Torque_Drive_South_coefficient_20_north_U10 = (1000*Q_Drive_South_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_south*4.12)
Torque_South_End_coefficient_20_north_U10 = (1000*Q_South_End_20_north_U10)/(0.5*1*(Windspeed_20_north_U10)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_20_north_U10 = np.mean(Torque_Drive_North_coefficient_20_north_U10)
Torque_Drive_North_coefficient_std_20_north_U10 = np.std(Torque_Drive_North_coefficient_20_north_U10)
Torque_Drive_North_coefficient_peak_20_north_U10 = Torque_Drive_North_coefficient_mean_20_north_U10+3*Torque_Drive_North_coefficient_std_20_north_U10*np.sign(Torque_Drive_North_coefficient_mean_20_north_U10)

Torque_Drive_South_coefficient_mean_20_north_U10 = np.mean(Torque_Drive_South_coefficient_20_north_U10)
Torque_Drive_South_coefficient_std_20_north_U10 = np.std(Torque_Drive_South_coefficient_20_north_U10)
Torque_Drive_South_coefficient_peak_20_north_U10 = Torque_Drive_South_coefficient_mean_20_north_U10+3*Torque_Drive_South_coefficient_std_20_north_U10*np.sign(Torque_Drive_South_coefficient_mean_20_north_U10)

Panel_defl_mid_mean_20_north_U10 = np.mean(Panel_defl_mid_20_north_U10)
Panel_defl_mid_std_20_north_U10 = np.std(Panel_defl_mid_20_north_U10)
Panel_defl_mid_peak_20_north_U10 = Panel_defl_mid_mean_20_north_U10+3*Panel_defl_mid_std_20_north_U10*np.sign(Panel_defl_mid_mean_20_north_U10)

Panel_defl_quart_mean_20_north_U10 = np.mean(Panel_defl_quart_20_north_U10)
Panel_defl_quart_std_20_north_U10 = np.std(Panel_defl_quart_20_north_U10)
Panel_defl_quart_peak_20_north_U10 = Panel_defl_quart_mean_20_north_U10+3*Panel_defl_quart_std_20_north_U10*np.sign(Panel_defl_quart_mean_20_north_U10)



plt.figure()
plt.hist(Pier_bending_20_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_20_north_U10))/len(Pier_bending_20_north_U10), density=False,alpha=0.5,label='Pier bending U10 north')
plt.hist(Normal_force_20_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_20_north_U10, bins=np.arange(-6, 2, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_north_U10))/len(Q_Drive_North_20_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Normal_force_20_north_U10, bins=np.arange(-6, 2, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-6,-4,-2,0,2])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_20_north_U10, bins=np.arange(-6, 2, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_North_20_north_U10))/len(Q_Drive_North_20_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Q_Drive_South_20_north_U10, bins=np.arange(-6, 2, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_South_20_north_U10))/len(Q_Drive_South_20_north_U10), density=False,alpha=0.3,label='Drive south U10 north')
plt.hist(Q_South_End_20_north_U10, bins=np.arange(-6, 2, 0.01), edgecolor='none',weights=np.ones(len(Q_South_End_20_north_U10))/len(Q_South_End_20_north_U10), density=False,alpha=0.3,label='South end U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-6,-4,-2,0,2])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_20_west_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_20_west_U20))/len(Panel_defl_mid_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_mid_20_northwest_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_20_northwest_U20))/len(Panel_defl_mid_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_mid_20_north_U10, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_20_north_U10))/len(Panel_defl_mid_20_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection mid (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_quart_20_west_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_20_west_U20))/len(Panel_defl_quart_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_quart_20_northwest_U20, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_20_northwest_U20))/len(Panel_defl_quart_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_quart_20_north_U10, bins=np.arange(-10, 20, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_20_north_U10))/len(Panel_defl_quart_20_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection quart (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_north_coefficient_20_west_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_north_coefficient_20_northwest_U20, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_north_coefficient_20_north_U10, bins=np.arange(-2.5, 0, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('North net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-2.5,-2,-1.5,-1,-0.5,0])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_coefficient_20_west_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_coefficient_20_northwest_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_coefficient_20_north_U10, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([0,0.5,1,1.5,2,2.5])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_end_coefficient_20_west_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_end_coefficient_20_northwest_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_20_northwest_U20))/len(Normal_force_south_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_end_coefficient_20_north_U10, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_end_20_north_U10))/len(Normal_force_south_end_20_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South end net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([0,0.5,1,1.5,2,2.5])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_20_west_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_North_coefficient_20_northwest_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_North_coefficient_20_north_U10, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('North drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.4,-0.3,-0.2,-0.1,0,0.1])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_South_coefficient_20_west_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_South_coefficient_20_northwest_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_South_coefficient_20_north_U10, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.1,0,0.1,0.2,0.3])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_South_End_coefficient_20_west_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_west_U20))/len(Normal_force_20_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_South_End_coefficient_20_northwest_U20, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_northwest_U20))/len(Normal_force_20_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_South_End_coefficient_20_north_U10, bins=np.arange(-0.1, 0.3, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_20_north_U10))/len(Normal_force_20_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South end drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.1,0,0.1,0.2,0.3])
plt.legend(loc='upper right',fontsize=10)
plt.show()


# Estimate normal force from pier bending moment at -10 deg
tilt = -10      # tilt angle (west side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)

import numpy as np
import math

index_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_neg10_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Windspeed_neg10_west_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Pier_bending_neg10_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Normal_force_neg10_west_U20 = Pier_bending_neg10_west_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg10_west_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_Drive_South_neg10_west_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_South_End_neg10_west_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Panel_defl_mid_neg10_west_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Panel_defl_quart_neg10_west_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Aero_center_Drive_North_west_U20 = Q_Drive_North_neg10_west_U20/Normal_force_neg10_west_U20 
Aero_center_Drive_South_west_U20 = Q_Drive_South_neg10_west_U20/Normal_force_neg10_west_U20 
Aero_center_South_End_west_U20 = Q_South_End_neg10_west_U20/Normal_force_neg10_west_U20 

Normal_force_north_neg10_west_U20 = Q_Drive_North_neg10_west_U20/(0.2*4.12)
Normal_force_south_neg10_west_U20 = Q_Drive_South_neg10_west_U20/(0.2*4.12)
Normal_force_south_end_neg10_west_U20 = Q_South_End_neg10_west_U20/(0.2*4.12)

Drag_force = Q_Drive_North*np.sin(np.radians(10))/(0.2*4.12)
Lift_force = -1*Q_Drive_North*np.cos(np.radians(10))/(0.2*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg10_west_U20 = (1000*Normal_force_north_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_north)
Normal_force_A_south_coefficient_neg10_west_U20 = (1000*Normal_force_south_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_south)
Normal_force_A_south_end_coefficient_neg10_west_U20 = (1000*Normal_force_south_end_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_south_end)

Drag_coefficient_north_neg10_west_U20 = Normal_force_A_north_coefficient_neg10_west_U20*np.sin(np.radians(10))
Lift_coefficient_north_neg10_west_U20 = Normal_force_A_north_coefficient_neg10_west_U20*np.cos(np.radians(10))
Drag_coefficient_south_neg10_west_U20 = Normal_force_A_south_coefficient_neg10_west_U20*np.sin(np.radians(10))
Lift_coefficient_south_neg10_west_U20 = Normal_force_A_south_coefficient_neg10_west_U20*np.cos(np.radians(10))
Drag_coefficient_south_end_neg10_west_U20 = Normal_force_A_south_end_coefficient_neg10_west_U20*np.sin(np.radians(10))
Lift_coefficient_south_end_neg10_west_U20 = Normal_force_A_south_end_coefficient_neg10_west_U20*np.cos(np.radians(10))

Drag_coefficient_north_mean_neg10_west_U20 = np.mean(Drag_coefficient_north_neg10_west_U20)
Drag_coefficient_north_std_neg10_west_U20 = np.std(Drag_coefficient_north_neg10_west_U20)
Drag_coefficient_north_peak_neg10_west_U20 = Drag_coefficient_north_mean_neg10_west_U20+3*Drag_coefficient_north_std_neg10_west_U20*np.sign(Drag_coefficient_north_mean_neg10_west_U20)
Lift_coefficient_north_mean_neg10_west_U20 = np.mean(Lift_coefficient_north_neg10_west_U20)
Lift_coefficient_north_std_neg10_west_U20 = np.std(Lift_coefficient_north_neg10_west_U20)
Lift_coefficient_north_peak_neg10_west_U20 = Lift_coefficient_north_mean_neg10_west_U20+3*Lift_coefficient_north_std_neg10_west_U20*np.sign(Lift_coefficient_north_mean_neg10_west_U20)

Drag_coefficient_south_mean_neg10_west_U20 = np.mean(Drag_coefficient_south_neg10_west_U20)
Drag_coefficient_south_std_neg10_west_U20 = np.std(Drag_coefficient_south_neg10_west_U20)
Drag_coefficient_south_peak_neg10_west_U20 = Drag_coefficient_south_mean_neg10_west_U20+3*Drag_coefficient_south_std_neg10_west_U20*np.sign(Drag_coefficient_south_mean_neg10_west_U20)
Lift_coefficient_south_mean_neg10_west_U20 = np.mean(Lift_coefficient_south_neg10_west_U20)
Lift_coefficient_south_std_neg10_west_U20 = np.std(Lift_coefficient_south_neg10_west_U20)
Lift_coefficient_south_peak_neg10_west_U20 = Lift_coefficient_south_mean_neg10_west_U20+3*Lift_coefficient_south_std_neg10_west_U20*np.sign(Lift_coefficient_south_mean_neg10_west_U20)

Normal_force_coefficient_neg10_west_U20 = (1000*Normal_force_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2)
Normal_force_coefficient_mean_neg10_west_U20 = np.mean(Normal_force_coefficient_neg10_west_U20)
Normal_force_coefficient_std_neg10_west_U20 = np.std(Normal_force_coefficient_neg10_west_U20)
Normal_force_coefficient_max_neg10_west_U20 = np.max(Normal_force_coefficient_neg10_west_U20)
Normal_force_coefficient_min_neg10_west_U20 = np.min(Normal_force_coefficient_neg10_west_U20)

Torque_Drive_North_coefficient_neg10_west_U20 = (1000*Q_Drive_North_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg10_west_U20 = (1000*Q_Drive_South_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_south*4.12)
Torque_South_End_coefficient_neg10_west_U20 = (1000*Q_South_End_neg10_west_U20)/(0.5*1*(Windspeed_neg10_west_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg10_west_U20 = np.mean(Torque_Drive_North_coefficient_neg10_west_U20)
Torque_Drive_North_coefficient_std_neg10_west_U20 = np.std(Torque_Drive_North_coefficient_neg10_west_U20)
Torque_Drive_North_coefficient_peak_neg10_west_U20 = Torque_Drive_North_coefficient_mean_neg10_west_U20+3*Torque_Drive_North_coefficient_std_neg10_west_U20*np.sign(Torque_Drive_North_coefficient_mean_neg10_west_U20)

Torque_Drive_South_coefficient_mean_neg10_west_U20 = np.mean(Torque_Drive_South_coefficient_neg10_west_U20)
Torque_Drive_South_coefficient_std_neg10_west_U20 = np.std(Torque_Drive_South_coefficient_neg10_west_U20)
Torque_Drive_South_coefficient_peak_neg10_west_U20 = Torque_Drive_South_coefficient_mean_neg10_west_U20+3*Torque_Drive_South_coefficient_std_neg10_west_U20*np.sign(Torque_Drive_South_coefficient_mean_neg10_west_U20)

Panel_defl_mid_mean_neg10_west_U20 = np.mean(Panel_defl_mid_neg10_west_U20)
Panel_defl_mid_std_neg10_west_U20 = np.std(Panel_defl_mid_neg10_west_U20)
Panel_defl_mid_peak_neg10_west_U20 = Panel_defl_mid_mean_neg10_west_U20+3*Panel_defl_mid_std_neg10_west_U20*np.sign(Panel_defl_mid_mean_neg10_west_U20)

Panel_defl_quart_mean_neg10_west_U20 = np.mean(Panel_defl_quart_neg10_west_U20)
Panel_defl_quart_std_neg10_west_U20 = np.std(Panel_defl_quart_neg10_west_U20)
Panel_defl_quart_peak_neg10_west_U20 = Panel_defl_quart_mean_neg10_west_U20+3*Panel_defl_quart_std_neg10_west_U20*np.sign(Panel_defl_quart_mean_neg10_west_U20)


index_neg10_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5))[1]

index_neg10_west_U20_max_Q_Drive_North = index_neg10_west_U20[np.argmax(Q_Drive_North_neg10_west_U20)]
index_neg10_west_U20_max_panel_defl_mid = index_neg10_west_U20[np.argmin(Panel_defl_mid_neg10_west_U20)]

index_10min_neg10_west_U20_max_Q_Drive_North = index_neg10_west_U20_max_Q_Drive_North // 30000
index_10min_neg10_west_U20_max_panel_defl_mid = index_neg10_west_U20_max_panel_defl_mid // 30000

time_series_start_10min_neg10_west_U20_max_Q_Drive_North = time_index_datetime[index_10min_neg10_west_U20_max_Q_Drive_North]
time_series_start_10min_neg10_west_U20_max_panel_defl_mid = time_index_datetime[index_10min_neg10_west_U20_max_panel_defl_mid]

from datetime import datetime
import time
from datetime import datetime, timedelta
import scipy as sp
import scipy.signal
import scipy.signal as signal

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

heights = [2.23,2.23,2.26] 
fs = 50

time_series_10min_neg10_west_U20_max_Q_Drive_North = pd.date_range(
    start=time_series_start_10min_neg10_west_U20_max_Q_Drive_North,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_u[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_v[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_w[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_Temperature[index_10min_neg10_west_U20_max_Q_Drive_North,:]

Sonic_1_3DWindSpeed_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_3DWindSpeed[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Sonic_1_WindDirection_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_WindDirection[index_10min_neg10_west_U20_max_Q_Drive_North,:]

Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Panel_defl_mid_10min_neg10_west_U20_max_Q_Drive_North = Panel_defl_mid[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Drag_force_10min_neg10_west_U20_max_Q_Drive_North = Drag_force[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Lift_force_10min_neg10_west_U20_max_Q_Drive_North = Lift_force[index_10min_neg10_west_U20_max_Q_Drive_North,:]

Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North = Tracker_angle_drive[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Drag_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North = Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North)))/(0.2*4.12)
Lift_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North = -1*Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North)))/(0.2*4.12)


# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[1]: Sonic_1_3DWindSpeed_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[2]: Sonic_1_WindDirection_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[3]: Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[4]: Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[5]: Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[6]: Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[7]: Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North,    
    column_names[8]: Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[9]: Panel_defl_mid_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[10]: Drag_force_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[11]: Lift_force_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[12]: Drag_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North,
    column_names[13]: Lift_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North,
}

DuraMAT_tiltneg10deg_max_Q_Drive_North_10min_timeseries = pd.DataFrame(data)
DuraMAT_tiltneg10deg_max_Q_Drive_North_10min_timeseries.to_csv('DuraMAT_tiltneg10deg_max_Q_Drive_North_10min_timeseries.csv', index=False)


import matplotlib.pyplot as plt
import matplotlib.dates as mdates

fig, ax = plt.subplots()
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North,label= 'u (m/s)')
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North,label= 'v (m/s)')
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North,label= 'w (m/s)')
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North,label= 'T (°C)')
ax.set_xlabel('Time')
ax.set_ylabel('Sonic anemometer data')
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10)
ax.set_ylim([-30,15])
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

#fig.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d %H:%M'))
#fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))

Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Panel_defl_mid_10min_neg10_west_U20_max_Q_Drive_North = Panel_defl_mid[index_10min_neg10_west_U20_max_Q_Drive_North,:]
AccNW_X_10min_neg10_west_U20_max_Q_Drive_North = AccNW_X[index_10min_neg10_west_U20_max_Q_Drive_North,:]
AccNW_Y_10min_neg10_west_U20_max_Q_Drive_North = AccNW_Y[index_10min_neg10_west_U20_max_Q_Drive_North,:]
AccNE_X_10min_neg10_west_U20_max_Q_Drive_North = AccNE_X[index_10min_neg10_west_U20_max_Q_Drive_North,:]
AccNE_Y_10min_neg10_west_U20_max_Q_Drive_North = AccNE_Y[index_10min_neg10_west_U20_max_Q_Drive_North,:]

Drag_force_10min_neg10_west_U20_max_Q_Drive_North = -1*Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North*np.sin(np.radians(20))/(0.15*4.12)
Lift_force_10min_neg10_west_U20_max_Q_Drive_North = -1*Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North*np.cos(np.radians(20))/(0.15*4.12)

Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North = Tracker_angle_drive[index_10min_neg10_west_U20_max_Q_Drive_North,:]
Drag_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_neg10_west_U20_max_Q_Drive_North,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North)))/(0.15*4.12)
Lift_force_tracker_angle_10min_neg10_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_neg10_west_U20_max_Q_Drive_North,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_neg10_west_U20_max_Q_Drive_North)))/(0.15*4.12)

fig, ax = plt.subplots()
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Q_Drive_North_10min_neg10_west_U20_max_Q_Drive_North,label= 'Drive torque (kNm)')
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Panel_defl_mid_10min_neg10_west_U20_max_Q_Drive_North,label= 'Panel deflection (mm)')
ax.set_xlabel('Time')
ax.set_ylabel('Loads data')
ax.legend(fontsize = 9, loc='upper right')
ax.set_ylim([-15,25])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()

fig, ax = plt.subplots()
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,AccNW_X_10min_neg10_west_U20_max_Q_Drive_North,label= 'NW X (g)')
ax.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,AccNW_Y_10min_neg10_west_U20_max_Q_Drive_North,label= 'NW Y (g)')
ax.set_xlabel('Time')
ax.set_ylabel('Acceleration data')
ax.legend(fontsize = 8, loc='upper left')
ax.set_ylim([-5,3])
#ax.legend(bbox_to_anchor=(1.05, 1), fontsize = 10, loc='upper left', borderaxespad=0.)
locator = mdates.AutoDateLocator()
formatter = mdates.ConciseDateFormatter(locator)
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)
fig.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=1))
fig.autofmt_xdate()




import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North,alpha=0.5,label='u')
ax1.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North,alpha=0.5,label='v')
ax1.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North,alpha=0.5,label='w')
plt.ylabel('Wind speed (m/s)')
plt.title('Max drive torque (tilt = -10 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North,alpha=0.5,color='red',label='temperature')
ax2.set_ylabel('Temperature ($^\circ$C)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-10, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

Sonic_1_umag_10min_neg10_west_U20_max_Q_Drive_North = (Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North**2+Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North**2)**0.5;
Sonic_1_umagmean_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_umag_10min_neg10_west_U20_max_Q_Drive_North.mean()
Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North.mean()
Sonic_1_ustd_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North.std()
Sonic_1_Iu_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_ustd_10min_neg10_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Sonic_1_vmean_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North.mean()
Sonic_1_vstd_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North.std()
Sonic_1_Iv_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_vstd_10min_neg10_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Sonic_1_wmean_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North.mean()
Sonic_1_wstd_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North.std()
Sonic_1_Iw_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_wstd_10min_neg10_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Sonic_1_tmean_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North.mean()
Sonic_1_tstd_10min_neg10_west_U20_max_Q_Drive_North = Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North.std()

U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_u_10min_neg10_west_U20_max_Q_Drive_North)
U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) 
V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_v_10min_neg10_west_U20_max_Q_Drive_North)
V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) 
W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_w_10min_neg10_west_U20_max_Q_Drive_North)
W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) 
t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_t_10min_neg10_west_U20_max_Q_Drive_North)
t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) 

Sonic_1_uv_10min_neg10_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean()*V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean());
Sonic_1_vw_10min_neg10_west_U20_max_Q_Drive_North = (V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North).mean()-(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean());
Sonic_1_uw_10min_neg10_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean());
Sonic_1_wT_10min_neg10_west_U20_max_Q_Drive_North = (W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North).mean()-(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean()*t_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.mean());

utau_10min_neg10_west_U20_max_Q_Drive_North = (Sonic_1_uw_10min_neg10_west_U20_max_Q_Drive_North**2+Sonic_1_vw_10min_neg10_west_U20_max_Q_Drive_North**2)**(1/4) 
L_10min_neg10_west_U20_max_Q_Drive_North = -1*(utau_10min_neg10_west_U20_max_Q_Drive_North**3)/(0.4*(9.81/(Sonic_1_tmean_10min_neg10_west_U20_max_Q_Drive_North+273.15))*Sonic_1_wT_10min_neg10_west_U20_max_Q_Drive_North)
zL_10min_neg10_west_U20_max_Q_Drive_North = heights[0]/L_10min_neg10_west_U20_max_Q_Drive_North
Sonic_1_uprimewprime_10min_neg10_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)

autocorr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = np.correlate(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) * np.dot(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) + 1, len(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))
Y = (lags, autocorr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)
Lux_10min_neg10_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Lux_10min_neg10_west_U20_max_Q_Drive_North = Lux_10min_neg10_west_U20_max_Q_Drive_North[Lux_10min_neg10_west_U20_max_Q_Drive_North>0]

autocorrv_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = np.correlate(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrv_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) * np.dot(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsv = np.arange(-len(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) + 1, len(V_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsv, autocorrv_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)
Lvx_10min_neg10_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Lvx_10min_neg10_west_U20_max_Q_Drive_North = Lvx_10min_neg10_west_U20_max_Q_Drive_North[Lvx_10min_neg10_west_U20_max_Q_Drive_North>0]

autocorrw_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = np.correlate(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrw_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) * np.dot(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsw = np.arange(-len(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()) + 1, len(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsw, autocorrw_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)
Lwx_10min_neg10_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North)
Lwx_10min_neg10_west_U20_max_Q_Drive_North = Lwx_10min_neg10_west_U20_max_Q_Drive_North[Lwx_10min_neg10_west_U20_max_Q_Drive_North>0]

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

overlap = 0
nblock = len(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)
win = np.hamming(math.floor(nblock/10))

f_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North, Pxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = welch(U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = f_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North
nPxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = (f_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*Pxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)/Sonic_1_ustd_10min_neg10_west_U20_max_Q_Drive_North**2            
      
f_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North, Pxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = welch(W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = f_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_neg10_west_U20_max_Q_Drive_North
nPxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = (f_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North*Pxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)/Sonic_1_wstd_10min_neg10_west_U20_max_Q_Drive_North**2
             
# Smooth high frequency region

index_highfreq_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = list(np.where([abs(nf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = nPxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[index_highfreq_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)]
nPxxf_smooth_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North,200)
nPxxf_mod_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = [nPxxf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0:index_highfreq_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North]

index_highfreq_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = list(np.where([abs(nf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = nPxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[index_highfreq_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North)]
nPxxf_smooth_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North,200)
nPxxf_mod_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North = [nPxxf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0:index_highfreq_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North]

    plt.figure()
    plt.subplot(1, 2, 1)
    plt.loglog(abs(nf_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_U_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[1], label='2.23m')                    
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_u/\sigma_u$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()
    
    plt.subplot(1, 2, 2)
    plt.loglog(abs(nf_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_W_corr_Sonic_1_10min_neg10_west_U20_max_Q_Drive_North[1], label='2.23m')                   
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_w/\sigma_w$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()


time_start_10min_neg10_west_U20_max_panel_defl_mid = time_series_start_10min_neg10_west_U20_max_panel_defl_mid.timestamp()
time_end_10min_neg10_west_U20_max_panel_defl_mid = time_start_10min_neg10_west_U20_max_panel_defl_mid + (10*60)
time_10min_neg10_west_U20_max_panel_defl_mid = np.linspace(time_start_10min_neg10_west_U20_max_panel_defl_mid,time_end_10min_neg10_west_U20_max_panel_defl_mid,30000)
time_series_10min_neg10_west_U20_max_panel_defl_mid = [datetime.fromtimestamp(ts) for ts in time_10min_neg10_west_U20_max_panel_defl_mid]

Drag_force = Q_Drive_North*np.sin(np.radians(10))/(0.2*4.12)
Lift_force = -1*Q_Drive_North*np.cos(np.radians(10))/(0.2*4.12)

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Drag_force[index_10min_neg10_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max drive torque (tilt = -10 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 10)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Lift_force[index_10min_neg10_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 10)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Q_Drive_North[index_10min_neg10_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max drive torque (tilt = -10 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 30)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg10_west_U20_max_Q_Drive_North,Panel_defl_mid[index_10min_neg10_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-25, 5)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Drag_force[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max panel deflection (tilt = -10 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 10)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Lift_force[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-30, 10)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Q_Drive_North[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max panel deflection (tilt = -10 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 30)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Panel_defl_mid[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-25, 5)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Tilt angle (deg)')
plt.title('Max panel deflection (tilt = -10 deg)')


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_neg10_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_neg10_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')

fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_neg10_west_U20,label='Pier bending U20')
plt.plot(Normal_force_neg10_west_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_neg10_west_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Q_Drive_North_neg10_west_U20, bins=np.arange(-4, 20, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_west_U20))/len(Q_Drive_North_neg10_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Normal_force_neg10_west_U20, bins=np.arange(-4, 20, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg10_west_U20, bins=np.arange(-14, 14, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_west_U20))/len(Q_Drive_North_neg10_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Q_Drive_South_neg10_west_U20, bins=np.arange(-14, 14, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg10_west_U20))/len(Q_Drive_South_neg10_west_U20), density=False,alpha=0.3,label='Drive south U20 west')
plt.hist(Q_South_End_neg10_west_U20, bins=np.arange(-14, 14, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_neg10_west_U20))/len(Q_South_End_neg10_west_U20), density=False,alpha=0.3,label='South end U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.hist(Normal_force_A_coefficient_neg10_west_U20, bins=np.arange(0, 3, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([0,1,2,3])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_coefficient_neg10_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-5,0,5,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()


index_northwest_U20 = np.where((Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_neg10_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Windspeed_neg10_northwest_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Pier_bending_neg10_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Normal_force_neg10_northwest_U20 = Pier_bending_neg10_northwest_U20/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg10_northwest_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_Drive_South_neg10_northwest_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_South_End_neg10_northwest_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Panel_defl_mid_neg10_northwest_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Panel_defl_quart_neg10_northwest_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 295) & (Sonic_1_WindDirection_vector < 315) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Normal_force_north_neg10_northwest_U20 = Q_Drive_North_neg10_northwest_U20/(0.2*4.12)
Normal_force_south_neg10_northwest_U20 = Q_Drive_South_neg10_northwest_U20/(0.2*4.12)
Normal_force_south_end_neg10_northwest_U20 = Q_South_End_neg10_northwest_U20/(0.2*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg10_northwest_U20 = (1000*Normal_force_north_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_north)
Normal_force_A_south_coefficient_neg10_northwest_U20 = (1000*Normal_force_south_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_south)
Normal_force_A_south_end_coefficient_neg10_northwest_U20 = (1000*Normal_force_south_end_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_south_end)

Drag_coefficient_north_neg10_northwest_U20 = Normal_force_A_north_coefficient_neg10_northwest_U20*np.sin(np.radians(10))
Lift_coefficient_north_neg10_northwest_U20 = Normal_force_A_north_coefficient_neg10_northwest_U20*np.cos(np.radians(10))
Drag_coefficient_south_neg10_northwest_U20 = Normal_force_A_south_coefficient_neg10_northwest_U20*np.sin(np.radians(10))
Lift_coefficient_south_neg10_northwest_U20 = Normal_force_A_south_coefficient_neg10_northwest_U20*np.cos(np.radians(10))
Drag_coefficient_south_end_neg10_northwest_U20 = Normal_force_A_south_end_coefficient_neg10_northwest_U20*np.sin(np.radians(10))
Lift_coefficient_south_end_neg10_northwest_U20 = Normal_force_A_south_end_coefficient_neg10_northwest_U20*np.cos(np.radians(10))

Drag_coefficient_north_mean_neg10_northwest_U20 = np.mean(Drag_coefficient_north_neg10_northwest_U20)
Drag_coefficient_north_std_neg10_northwest_U20 = np.std(Drag_coefficient_north_neg10_northwest_U20)
Drag_coefficient_north_peak_neg10_northwest_U20 = Drag_coefficient_north_mean_neg10_northwest_U20+3*Drag_coefficient_north_std_neg10_northwest_U20*np.sign(Drag_coefficient_north_mean_neg10_northwest_U20)
Lift_coefficient_north_mean_neg10_northwest_U20 = np.mean(Lift_coefficient_north_neg10_northwest_U20)
Lift_coefficient_north_std_neg10_northwest_U20 = np.std(Lift_coefficient_north_neg10_northwest_U20)
Lift_coefficient_north_peak_neg10_northwest_U20 = Lift_coefficient_north_mean_neg10_northwest_U20+3*Lift_coefficient_north_std_neg10_northwest_U20*np.sign(Lift_coefficient_north_mean_neg10_northwest_U20)

Drag_coefficient_south_mean_neg10_northwest_U20 = np.mean(Drag_coefficient_south_neg10_northwest_U20)
Drag_coefficient_south_std_neg10_northwest_U20 = np.std(Drag_coefficient_south_neg10_northwest_U20)
Drag_coefficient_south_peak_neg10_northwest_U20 = Drag_coefficient_south_mean_neg10_northwest_U20+3*Drag_coefficient_south_std_neg10_northwest_U20*np.sign(Drag_coefficient_south_mean_neg10_northwest_U20)
Lift_coefficient_south_mean_neg10_northwest_U20 = np.mean(Lift_coefficient_south_neg10_northwest_U20)
Lift_coefficient_south_std_neg10_northwest_U20 = np.std(Lift_coefficient_south_neg10_northwest_U20)
Lift_coefficient_south_peak_neg10_northwest_U20 = Lift_coefficient_south_mean_neg10_northwest_U20+3*Lift_coefficient_south_std_neg10_northwest_U20*np.sign(Lift_coefficient_south_mean_neg10_northwest_U20)

Normal_force_coefficient_neg10_northwest_U20 = (1000*Normal_force_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2)
Normal_force_coefficient_mean_neg10_northwest_U20 = np.mean(Normal_force_coefficient_neg10_northwest_U20)
Normal_force_coefficient_std_neg10_northwest_U20 = np.std(Normal_force_coefficient_neg10_northwest_U20)
Normal_force_coefficient_max_neg10_northwest_U20 = np.max(Normal_force_coefficient_neg10_northwest_U20)
Normal_force_coefficient_min_neg10_northwest_U20 = np.min(Normal_force_coefficient_neg10_northwest_U20)

Torque_Drive_North_coefficient_neg10_northwest_U20 = (1000*Q_Drive_North_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg10_northwest_U20 = (1000*Q_Drive_South_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_south*4.12)
Torque_South_End_coefficient_neg10_northwest_U20 = (1000*Q_South_End_neg10_northwest_U20)/(0.5*1*(Windspeed_neg10_northwest_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg10_northwest_U20 = np.mean(Torque_Drive_North_coefficient_neg10_northwest_U20)
Torque_Drive_North_coefficient_std_neg10_northwest_U20 = np.std(Torque_Drive_North_coefficient_neg10_northwest_U20)
Torque_Drive_North_coefficient_peak_neg10_northwest_U20 = Torque_Drive_North_coefficient_mean_neg10_northwest_U20+3*Torque_Drive_North_coefficient_std_neg10_northwest_U20*np.sign(Torque_Drive_North_coefficient_mean_neg10_northwest_U20)

Torque_Drive_South_coefficient_mean_neg10_northwest_U20 = np.mean(Torque_Drive_South_coefficient_neg10_northwest_U20)
Torque_Drive_South_coefficient_std_neg10_northwest_U20 = np.std(Torque_Drive_South_coefficient_neg10_northwest_U20)
Torque_Drive_South_coefficient_peak_neg10_northwest_U20 = Torque_Drive_South_coefficient_mean_neg10_northwest_U20+3*Torque_Drive_South_coefficient_std_neg10_northwest_U20*np.sign(Torque_Drive_South_coefficient_mean_neg10_northwest_U20)

Panel_defl_mid_mean_neg10_northwest_U20 = np.mean(Panel_defl_mid_neg10_northwest_U20)
Panel_defl_mid_std_neg10_northwest_U20 = np.std(Panel_defl_mid_neg10_northwest_U20)
Panel_defl_mid_peak_neg10_northwest_U20 = Panel_defl_mid_mean_neg10_northwest_U20+3*Panel_defl_mid_std_neg10_northwest_U20*np.sign(Panel_defl_mid_mean_neg10_northwest_U20)

Panel_defl_quart_mean_neg10_northwest_U20 = np.mean(Panel_defl_quart_neg10_northwest_U20)
Panel_defl_quart_std_neg10_northwest_U20 = np.std(Panel_defl_quart_neg10_northwest_U20)
Panel_defl_quart_peak_neg10_northwest_U20 = Panel_defl_quart_mean_neg10_northwest_U20+3*Panel_defl_quart_std_neg10_northwest_U20*np.sign(Panel_defl_quart_mean_neg10_northwest_U20)



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Pier_bending_neg10_northwest_U20,label='Pier bending U20')
plt.plot(Normal_force_neg10_northwest_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_neg10_northwest_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Q_Drive_North_neg10_northwest_U20, bins=np.arange(-4, 20, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_northwest_U20))/len(Q_Drive_North_neg10_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Normal_force_neg10_northwest_U20, bins=np.arange(-4, 20, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-4,-2,0,2,4,6,8,10,12,14,16,18,20])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg10_northwest_U20, bins=np.arange(-12, 12, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_northwest_U20))/len(Q_Drive_North_neg10_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Q_Drive_South_neg10_northwest_U20, bins=np.arange(-12, 12, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg10_northwest_U20))/len(Q_Drive_South_neg10_northwest_U20), density=False,alpha=0.3,label='Drive south U20 northwest')
plt.hist(Q_South_End_neg10_northwest_U20, bins=np.arange(-12, 12, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_neg10_northwest_U20))/len(Q_South_End_neg10_northwest_U20), density=False,alpha=0.3,label='South end U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12])
plt.legend(loc='upper right',fontsize=10)
plt.show()


plt.figure()
plt.figure()
plt.hist(Normal_force_A_coefficient_neg10_west_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
plt.hist(Normal_force_A_coefficient_neg10_northwest_U20, bins=np.arange(-0.5, 1.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,0,0.5,1,1.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_neg10_west_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='Drive north U20 west')
plt.hist(Torque_Drive_North_coefficient_neg10_northwest_U20, bins=np.arange(-0.5, 0.5, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='Drive north U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.5,-0.25,0,0.25,0.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_coefficient_neg10_northwest_U20, bins=np.arange(0, 3, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Net pressure coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([0,1,2,3])
plt.legend(loc='upper left',fontsize=10)
plt.show()



index_north_U10 = np.where(((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]
Pier_bending_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10)]

Tracker_angle_neg10_north_U10 = Tracker_angle_drive_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Windspeed_neg10_north_U10 = Sonic_1_3DWindSpeed_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Pier_bending_neg10_north_U10 = Pier_bending_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Normal_force_neg10_north_U10 = Pier_bending_neg10_north_U10/(H*math.sin(math.radians(tilt)))

Q_Drive_North_neg10_north_U10 = Q_Drive_North_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_Drive_South_neg10_north_U10 = Q_Drive_South_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Q_South_End_neg10_north_U10 = Q_South_End_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Panel_defl_mid_neg10_north_U10 = Panel_defl_mid_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]
Panel_defl_quart_neg10_north_U10 = Panel_defl_quart_vector[((Sonic_1_WindDirection_vector > 350) | (Sonic_1_WindDirection_vector < 10)) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < -7.5) & (Tracker_angle_drive_vector > -12.5)]

Normal_force_north_neg10_north_U10 = Q_Drive_North_neg10_north_U10/(0.2*4.12)
Normal_force_south_neg10_north_U10 = Q_Drive_South_neg10_north_U10/(0.2*4.12)
Normal_force_south_end_neg10_north_U10 = Q_South_End_neg10_north_U10/(0.2*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_neg10_north_U10 = (1000*Normal_force_north_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_north)
Normal_force_A_south_coefficient_neg10_north_U10 = (1000*Normal_force_south_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_south)
Normal_force_A_south_end_coefficient_neg10_north_U10 = (1000*Normal_force_south_end_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_south_end)

Drag_coefficient_north_neg10_north_U10 = Normal_force_A_north_coefficient_neg10_north_U10*np.sin(np.radians(10))
Lift_coefficient_north_neg10_north_U10 = Normal_force_A_north_coefficient_neg10_north_U10*np.cos(np.radians(10))
Drag_coefficient_south_neg10_north_U10 = Normal_force_A_south_coefficient_neg10_north_U10*np.sin(np.radians(10))
Lift_coefficient_south_neg10_north_U10 = Normal_force_A_south_coefficient_neg10_north_U10*np.cos(np.radians(10))
Drag_coefficient_south_end_neg10_north_U10 = Normal_force_A_south_end_coefficient_neg10_north_U10*np.sin(np.radians(10))
Lift_coefficient_south_end_neg10_north_U10 = Normal_force_A_south_end_coefficient_neg10_north_U10*np.cos(np.radians(10))

Drag_coefficient_north_mean_neg10_north_U10 = np.mean(Drag_coefficient_north_neg10_north_U10)
Drag_coefficient_north_std_neg10_north_U10 = np.std(Drag_coefficient_north_neg10_north_U10)
Drag_coefficient_north_peak_neg10_north_U10 = Drag_coefficient_north_mean_neg10_north_U10+3*Drag_coefficient_north_std_neg10_north_U10*np.sign(Drag_coefficient_north_mean_neg10_north_U10)
Lift_coefficient_north_mean_neg10_north_U10 = np.mean(Lift_coefficient_north_neg10_north_U10)
Lift_coefficient_north_std_neg10_north_U10 = np.std(Lift_coefficient_north_neg10_north_U10)
Lift_coefficient_north_peak_neg10_north_U10 = Lift_coefficient_north_mean_neg10_north_U10+3*Lift_coefficient_north_std_neg10_north_U10*np.sign(Lift_coefficient_north_mean_neg10_north_U10)

Drag_coefficient_south_mean_neg10_north_U10 = np.mean(Drag_coefficient_south_neg10_north_U10)
Drag_coefficient_south_std_neg10_north_U10 = np.std(Drag_coefficient_south_neg10_north_U10)
Drag_coefficient_south_peak_neg10_north_U10 = Drag_coefficient_south_mean_neg10_north_U10+3*Drag_coefficient_south_std_neg10_north_U10*np.sign(Drag_coefficient_south_mean_neg10_north_U10)
Lift_coefficient_south_mean_neg10_north_U10 = np.mean(Lift_coefficient_south_neg10_north_U10)
Lift_coefficient_south_std_neg10_north_U10 = np.std(Lift_coefficient_south_neg10_north_U10)
Lift_coefficient_south_peak_neg10_north_U10 = Lift_coefficient_south_mean_neg10_north_U10+3*Lift_coefficient_south_std_neg10_north_U10*np.sign(Lift_coefficient_south_mean_neg10_north_U10)

Normal_force_coefficient_neg10_north_U10 = (1000*Normal_force_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2)
Normal_force_coefficient_mean_neg10_north_U10 = np.mean(Normal_force_coefficient_neg10_north_U10)
Normal_force_coefficient_std_neg10_north_U10 = np.std(Normal_force_coefficient_neg10_north_U10)
Normal_force_coefficient_max_neg10_north_U10 = np.max(Normal_force_coefficient_neg10_north_U10)
Normal_force_coefficient_min_neg10_north_U10 = np.min(Normal_force_coefficient_neg10_north_U10)

Torque_Drive_North_coefficient_neg10_north_U10 = (1000*Q_Drive_North_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_north*4.12)
Torque_Drive_South_coefficient_neg10_north_U10 = (1000*Q_Drive_South_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_south*4.12)
Torque_South_End_coefficient_neg10_north_U10 = (1000*Q_South_End_neg10_north_U10)/(0.5*1*(Windspeed_neg10_north_U10)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_neg10_north_U10 = np.mean(Torque_Drive_North_coefficient_neg10_north_U10)
Torque_Drive_North_coefficient_std_neg10_north_U10 = np.std(Torque_Drive_North_coefficient_neg10_north_U10)
Torque_Drive_North_coefficient_peak_neg10_north_U10 = Torque_Drive_North_coefficient_mean_neg10_north_U10+3*Torque_Drive_North_coefficient_std_neg10_north_U10*np.sign(Torque_Drive_North_coefficient_mean_neg10_north_U10)

Torque_Drive_South_coefficient_mean_neg10_north_U10 = np.mean(Torque_Drive_South_coefficient_neg10_north_U10)
Torque_Drive_South_coefficient_std_neg10_north_U10 = np.std(Torque_Drive_South_coefficient_neg10_north_U10)
Torque_Drive_South_coefficient_peak_neg10_north_U10 = Torque_Drive_South_coefficient_mean_neg10_north_U10+3*Torque_Drive_South_coefficient_std_neg10_north_U10*np.sign(Torque_Drive_South_coefficient_mean_neg10_north_U10)

Panel_defl_mid_mean_neg10_north_U10 = np.mean(Panel_defl_mid_neg10_north_U10)
Panel_defl_mid_std_neg10_north_U10 = np.std(Panel_defl_mid_neg10_north_U10)
Panel_defl_mid_peak_neg10_north_U10 = Panel_defl_mid_mean_neg10_north_U10+3*Panel_defl_mid_std_neg10_north_U10*np.sign(Panel_defl_mid_mean_neg10_north_U10)

Panel_defl_quart_mean_neg10_north_U10 = np.mean(Panel_defl_quart_neg10_north_U10)
Panel_defl_quart_std_neg10_north_U10 = np.std(Panel_defl_quart_neg10_north_U10)
Panel_defl_quart_peak_neg10_north_U10 = Panel_defl_quart_mean_neg10_north_U10+3*Panel_defl_quart_std_neg10_north_U10*np.sign(Panel_defl_quart_mean_neg10_north_U10)



plt.figure()
plt.hist(Pier_bending_neg10_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Pier_bending_neg10_north_U10))/len(Pier_bending_neg10_north_U10), density=False,alpha=0.5,label='Pier bending U10 north')
plt.hist(Normal_force_neg10_north_U10, bins=np.arange(-6, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg10_north_U10, bins=np.arange(-2, 4, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_north_U10))/len(Q_Drive_North_neg10_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Normal_force_neg10_north_U10, bins=np.arange(-2, 4, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='Normal force U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-2,-1,0,1,2,3,4])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_neg10_north_U10, bins=np.arange(-2, 4, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_North_neg10_north_U10))/len(Q_Drive_North_neg10_north_U10), density=False,alpha=0.5,label='Drive north U10 north')
plt.hist(Q_Drive_South_neg10_north_U10, bins=np.arange(-2, 4, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_South_neg10_north_U10))/len(Q_Drive_South_neg10_north_U10), density=False,alpha=0.3,label='Drive south U10 north')
plt.hist(Q_South_End_neg10_north_U10, bins=np.arange(-2, 4, 0.01), edgecolor='none',weights=np.ones(len(Q_South_End_neg10_north_U10))/len(Q_South_End_neg10_north_U10), density=False,alpha=0.3,label='South end U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 north')
plt.xticks([-2,-1,0,1,2,3,4])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_neg10_west_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg10_west_U20))/len(Panel_defl_mid_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_mid_neg10_northwest_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg10_northwest_U20))/len(Panel_defl_mid_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_mid_neg10_north_U10, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_neg10_north_U10))/len(Panel_defl_mid_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection mid (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-20,-18,-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.ylim(0,0.1)
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_quart_neg10_west_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg10_west_U20))/len(Panel_defl_quart_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_quart_neg10_northwest_U20, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg10_northwest_U20))/len(Panel_defl_quart_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_quart_neg10_north_U10, bins=np.arange(-20, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_neg10_north_U10))/len(Panel_defl_quart_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection quart (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-20,-18,-16,-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.ylim(0,0.1)
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_north_coefficient_neg10_west_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_north_coefficient_neg10_northwest_U20, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_north_coefficient_neg10_north_U10, bins=np.arange(0, 2.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('North net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([0,0.5,1,1.5,2,2.5])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_coefficient_neg10_west_U20, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_coefficient_neg10_northwest_U20, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_coefficient_neg10_north_U10, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-2.5,-2,-1.5,-1,-0.5,0,0.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_end_coefficient_neg10_west_U20, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_end_coefficient_neg10_northwest_U20, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_neg10_northwest_U20))/len(Normal_force_south_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_end_coefficient_neg10_north_U10, bins=np.arange(-2.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_end_neg10_north_U10))/len(Normal_force_south_end_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
plt.xlabel('South end net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-2.5,-2,-1.5,-1,-0.5,0,0.5])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_neg10_west_U20, bins=np.arange(-0.1, 0.4, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_North_coefficient_neg10_northwest_U20, bins=np.arange(-0.1, 0.4, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_North_coefficient_neg10_north_U10, bins=np.arange(-0.1, 0.4, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('North drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.1,0,0.1,0.2,0.3,0.4])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_South_coefficient_neg10_west_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_South_coefficient_neg10_northwest_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_South_coefficient_neg10_north_U10, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.4,-0.3,-0.2,-0.1,0,0.1])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_South_End_coefficient_neg10_west_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_west_U20))/len(Normal_force_neg10_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_South_End_coefficient_neg10_northwest_U20, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_northwest_U20))/len(Normal_force_neg10_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_South_End_coefficient_neg10_north_U10, bins=np.arange(-0.4, 0.1, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_neg10_north_U10))/len(Normal_force_neg10_north_U10), density=False,alpha=0.3,label='U10 north')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South end drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.4,-0.3,-0.2,-0.1,0,0.1])
plt.legend(loc='upper left',fontsize=10)
plt.show()




# Estimate normal force from pier bending moment at 0 deg
tilt = 0      # tilt angle (west side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)
d = 1.236	# distance of aerodynamic center from central horizontal axis of panel

import numpy as np
import math

index_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_0_west_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Windspeed_0_west_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Pier_bending_0_west_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Q_Drive_North_0_west_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_Drive_South_0_west_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_South_End_0_west_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Normal_force_0_west_U20 = Q_Drive_North_0_west_U20/d

Panel_defl_mid_0_west_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Panel_defl_quart_0_west_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Normal_force_north_0_west_U20 = Q_Drive_North_0_west_U20/(0.3*4.12)
Normal_force_south_0_west_U20 = Q_Drive_South_0_west_U20/(0.3*4.12)
Normal_force_south_end_0_west_U20 = Q_South_End_0_west_U20/(0.3*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_0_west_U20 = (1000*Normal_force_north_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_north)
Normal_force_A_south_coefficient_0_west_U20 = (1000*Normal_force_south_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_south)
Normal_force_A_south_end_coefficient_0_west_U20 = (1000*Normal_force_south_end_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_south_end)

Drag_coefficient_north_0_west_U20 = Normal_force_A_north_coefficient_0_west_U20*np.sin(np.radians(0))
Lift_coefficient_north_0_west_U20 = Normal_force_A_north_coefficient_0_west_U20*np.cos(np.radians(0))
Drag_coefficient_south_0_west_U20 = Normal_force_A_south_coefficient_0_west_U20*np.sin(np.radians(0))
Lift_coefficient_south_0_west_U20 = Normal_force_A_south_coefficient_0_west_U20*np.cos(np.radians(0))
Drag_coefficient_south_end_0_west_U20 = Normal_force_A_south_end_coefficient_0_west_U20*np.sin(np.radians(0))
Lift_coefficient_south_end_0_west_U20 = Normal_force_A_south_end_coefficient_0_west_U20*np.cos(np.radians(0))

Drag_coefficient_north_mean_0_west_U20 = np.mean(Drag_coefficient_north_0_west_U20)
Drag_coefficient_north_std_0_west_U20 = np.std(Drag_coefficient_north_0_west_U20)
Drag_coefficient_north_peak_0_west_U20 = Drag_coefficient_north_mean_0_west_U20+3*Drag_coefficient_north_std_0_west_U20*np.sign(Drag_coefficient_north_mean_0_west_U20)
Lift_coefficient_north_mean_0_west_U20 = np.mean(Lift_coefficient_north_0_west_U20)
Lift_coefficient_north_std_0_west_U20 = np.std(Lift_coefficient_north_0_west_U20)
Lift_coefficient_north_peak_0_west_U20 = Lift_coefficient_north_mean_0_west_U20+3*Lift_coefficient_north_std_0_west_U20*np.sign(Lift_coefficient_north_mean_0_west_U20)

Drag_coefficient_south_mean_0_west_U20 = np.mean(Drag_coefficient_south_0_west_U20)
Drag_coefficient_south_std_0_west_U20 = np.std(Drag_coefficient_south_0_west_U20)
Drag_coefficient_south_peak_0_west_U20 = Drag_coefficient_south_mean_0_west_U20+3*Drag_coefficient_south_std_0_west_U20*np.sign(Drag_coefficient_south_mean_0_west_U20)
Lift_coefficient_south_mean_0_west_U20 = np.mean(Lift_coefficient_south_0_west_U20)
Lift_coefficient_south_std_0_west_U20 = np.std(Lift_coefficient_south_0_west_U20)
Lift_coefficient_south_peak_0_west_U20 = Lift_coefficient_south_mean_0_west_U20+3*Lift_coefficient_south_std_0_west_U20*np.sign(Lift_coefficient_south_mean_0_west_U20)

Normal_force_coefficient_0_west_U20 = (1000*Normal_force_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2)
Normal_force_coefficient_mean_0_west_U20 = np.mean(Normal_force_coefficient_0_west_U20)
Normal_force_coefficient_std_0_west_U20 = np.std(Normal_force_coefficient_0_west_U20)
Normal_force_coefficient_max_0_west_U20 = np.max(Normal_force_coefficient_0_west_U20)
Normal_force_coefficient_min_0_west_U20 = np.min(Normal_force_coefficient_0_west_U20)

Torque_Drive_North_coefficient_0_west_U20 = (1000*Q_Drive_North_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_0_west_U20 = (1000*Q_Drive_South_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_south*4.12)
Torque_South_End_coefficient_0_west_U20 = (1000*Q_South_End_0_west_U20)/(0.5*1*(Windspeed_0_west_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_0_west_U20 = np.mean(Torque_Drive_North_coefficient_0_west_U20)
Torque_Drive_North_coefficient_std_0_west_U20 = np.std(Torque_Drive_North_coefficient_0_west_U20)
Torque_Drive_North_coefficient_peak_0_west_U20 = Torque_Drive_North_coefficient_mean_0_west_U20+3*Torque_Drive_North_coefficient_std_0_west_U20*np.sign(Torque_Drive_North_coefficient_mean_0_west_U20)

Torque_Drive_South_coefficient_mean_0_west_U20 = np.mean(Torque_Drive_South_coefficient_0_west_U20)
Torque_Drive_South_coefficient_std_0_west_U20 = np.std(Torque_Drive_South_coefficient_0_west_U20)
Torque_Drive_South_coefficient_peak_0_west_U20 = Torque_Drive_South_coefficient_mean_0_west_U20+3*Torque_Drive_South_coefficient_std_0_west_U20*np.sign(Torque_Drive_South_coefficient_mean_0_west_U20)

Panel_defl_mid_mean_0_west_U20 = np.mean(Panel_defl_mid_0_west_U20)
Panel_defl_mid_std_0_west_U20 = np.std(Panel_defl_mid_0_west_U20)
Panel_defl_mid_peak_0_west_U20 = Panel_defl_mid_mean_0_west_U20+3*Panel_defl_mid_std_0_west_U20*np.sign(Panel_defl_mid_mean_0_west_U20)

Panel_defl_quart_mean_0_west_U20 = np.mean(Panel_defl_quart_0_west_U20)
Panel_defl_quart_std_0_west_U20 = np.std(Panel_defl_quart_0_west_U20)
Panel_defl_quart_peak_0_west_U20 = Panel_defl_quart_mean_0_west_U20+3*Panel_defl_quart_std_0_west_U20*np.sign(Panel_defl_quart_mean_0_west_U20)


index_0_west_U20 = np.where((Sonic_1_WindDirection_vector > 260) & (Sonic_1_WindDirection_vector < 280) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3))[1]

index_0_west_U20_max_Q_Drive_North = index_0_west_U20[np.argmin(Q_Drive_North_0_west_U20)]
index_0_west_U20_max_panel_defl_mid = index_0_west_U20[np.argmax(Panel_defl_mid_0_west_U20)]

index_10min_0_west_U20_max_Q_Drive_North = index_0_west_U20_max_Q_Drive_North // 30000
index_10min_0_west_U20_max_panel_defl_mid = index_0_west_U20_max_panel_defl_mid // 30000

time_series_start_10min_0_west_U20_max_Q_Drive_North = time_index_datetime[index_10min_0_west_U20_max_Q_Drive_North]
time_series_start_10min_0_west_U20_max_panel_defl_mid = time_index_datetime[index_10min_0_west_U20_max_panel_defl_mid]

from datetime import datetime
import time
from datetime import datetime, timedelta

time_series_10min_0_west_U20_max_Q_Drive_North = pd.date_range(
    start=time_series_start_10min_0_west_U20_max_Q_Drive_North,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

time_series_10min_0_west_U20_max_panel_defl_mid = pd.date_range(
    start=time_series_start_10min_0_west_U20_max_panel_defl_mid,
    periods=30000,
    freq=f"{(10*60)/30000}S"  # evenly spaced over 10 min
)

Drag_force = Q_Drive_North*np.sin(np.radians(0))/(0.3*4.12)
Lift_force = -1*Q_Drive_North*np.cos(np.radians(0))/(0.3*4.12)


from datetime import datetime
import time
from datetime import datetime, timedelta
import scipy as sp
import scipy.signal
import scipy.signal as signal

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

heights = [2.23,2.23,2.26] 
fs = 50

time_start_10min_0_west_U20_max_Q_Drive_North = time_series_start_10min_0_west_U20_max_Q_Drive_North.timestamp()
time_end_10min_0_west_U20_max_Q_Drive_North = time_start_10min_0_west_U20_max_Q_Drive_North + (10*60)
time_10min_0_west_U20_max_Q_Drive_North = np.linspace(time_start_10min_0_west_U20_max_Q_Drive_North,time_end_10min_0_west_U20_max_Q_Drive_North,30000)
time_series_10min_0_west_U20_max_Q_Drive_North = [datetime.fromtimestamp(ts) for ts in time_10min_0_west_U20_max_Q_Drive_North]

Sonic_1_u_10min_0_west_U20_max_Q_Drive_North = Sonic_1_u[index_10min_0_west_U20_max_Q_Drive_North,:]
Sonic_1_v_10min_0_west_U20_max_Q_Drive_North = Sonic_1_v[index_10min_0_west_U20_max_Q_Drive_North,:]
Sonic_1_w_10min_0_west_U20_max_Q_Drive_North = Sonic_1_w[index_10min_0_west_U20_max_Q_Drive_North,:]
Sonic_1_t_10min_0_west_U20_max_Q_Drive_North = Sonic_1_Temperature[index_10min_0_west_U20_max_Q_Drive_North,:]

Sonic_1_3DWindSpeed_10min_0_west_U20_max_Q_Drive_North = Sonic_1_3DWindSpeed[index_10min_0_west_U20_max_Q_Drive_North,:]
Sonic_1_WindDirection_10min_0_west_U20_max_Q_Drive_North = Sonic_1_WindDirection[index_10min_0_west_U20_max_Q_Drive_North,:]

Q_Drive_North_10min_0_west_U20_max_Q_Drive_North = Q_Drive_North[index_10min_0_west_U20_max_Q_Drive_North,:]
Panel_defl_mid_10min_0_west_U20_max_Q_Drive_North = Panel_defl_mid[index_10min_0_west_U20_max_Q_Drive_North,:]
Drag_force_10min_0_west_U20_max_Q_Drive_North = Drag_force[index_10min_0_west_U20_max_Q_Drive_North,:]
Lift_force_10min_0_west_U20_max_Q_Drive_North = Lift_force[index_10min_0_west_U20_max_Q_Drive_North,:]

Tracker_angle_drive_10min_0_west_U20_max_Q_Drive_North = Tracker_angle_drive[index_10min_0_west_U20_max_Q_Drive_North,:]
Drag_force_tracker_angle_10min_0_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_0_west_U20_max_Q_Drive_North,:]*np.sin(np.radians(abs(Tracker_angle_drive_10min_0_west_U20_max_Q_Drive_North)))/(0.3*4.12)
Lift_force_tracker_angle_10min_0_west_U20_max_Q_Drive_North = -1*Q_Drive_North[index_10min_0_west_U20_max_Q_Drive_North,:]*np.cos(np.radians(abs(Tracker_angle_drive_10min_0_west_U20_max_Q_Drive_North)))/(0.3*4.12)

# Define column names
column_names = ['Time', '3D wind speed (m/s)', 'Wind direction (deg)', 'u (m/s)', 'v (m/s)', 'w (m/s)', 'temp (degC)', 'Drive tracker angle (deg)','Drive torque north (kNm)','Panel defl mid (mm)','Drag force (kN)','Lift force (kN)','Drag force tracker angle (kN)','Lift force tracker angle (kN)']

# Define data for each column
data = {
    column_names[0]: time_series_10min_0_west_U20_max_Q_Drive_North,
    column_names[1]: Sonic_1_3DWindSpeed_10min_0_west_U20_max_Q_Drive_North,
    column_names[2]: Sonic_1_WindDirection_10min_0_west_U20_max_Q_Drive_North,
    column_names[3]: Sonic_1_u_10min_0_west_U20_max_Q_Drive_North,
    column_names[4]: Sonic_1_v_10min_0_west_U20_max_Q_Drive_North,
    column_names[5]: Sonic_1_w_10min_0_west_U20_max_Q_Drive_North,
    column_names[6]: Sonic_1_t_10min_0_west_U20_max_Q_Drive_North,
    column_names[7]: Tracker_angle_drive_10min_0_west_U20_max_Q_Drive_North,    
    column_names[8]: Q_Drive_North_10min_0_west_U20_max_Q_Drive_North,
    column_names[9]: Panel_defl_mid_10min_0_west_U20_max_Q_Drive_North,
    column_names[10]: Drag_force_10min_0_west_U20_max_Q_Drive_North,
    column_names[11]: Lift_force_10min_0_west_U20_max_Q_Drive_North,
    column_names[12]: Drag_force_tracker_angle_10min_0_west_U20_max_Q_Drive_North,
    column_names[13]: Lift_force_tracker_angle_10min_0_west_U20_max_Q_Drive_North,
}

DuraMAT_tilt0deg_max_Q_Drive_North_10min_timeseries = pd.DataFrame(data)
DuraMAT_tilt0deg_max_Q_Drive_North_10min_timeseries.to_csv('DuraMAT_tilt0deg_max_Q_Drive_North_10min_timeseries.csv', index=False)


import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Sonic_1_u_10min_0_west_U20_max_Q_Drive_North,alpha=0.5,label='u')
ax1.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Sonic_1_v_10min_0_west_U20_max_Q_Drive_North,alpha=0.5,label='v')
ax1.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Sonic_1_w_10min_0_west_U20_max_Q_Drive_North,alpha=0.5,label='w')
plt.ylabel('Wind speed (m/s)')
plt.title('Max drive torque (tilt = 0 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-30, 20)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Sonic_1_t_10min_0_west_U20_max_Q_Drive_North,alpha=0.5,color='red',label='temperature')
ax2.set_ylabel('Temperature ($^\circ$C)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-10, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

Sonic_1_umag_10min_0_west_U20_max_Q_Drive_North = (Sonic_1_u_10min_0_west_U20_max_Q_Drive_North**2+Sonic_1_v_10min_0_west_U20_max_Q_Drive_North**2)**0.5;
Sonic_1_umagmean_10min_0_west_U20_max_Q_Drive_North = Sonic_1_umag_10min_0_west_U20_max_Q_Drive_North.mean()
Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North = Sonic_1_u_10min_0_west_U20_max_Q_Drive_North.mean()
Sonic_1_ustd_10min_0_west_U20_max_Q_Drive_North = Sonic_1_u_10min_0_west_U20_max_Q_Drive_North.std()
Sonic_1_Iu_10min_0_west_U20_max_Q_Drive_North = Sonic_1_ustd_10min_0_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Sonic_1_vmean_10min_0_west_U20_max_Q_Drive_North = Sonic_1_v_10min_0_west_U20_max_Q_Drive_North.mean()
Sonic_1_vstd_10min_0_west_U20_max_Q_Drive_North = Sonic_1_v_10min_0_west_U20_max_Q_Drive_North.std()
Sonic_1_Iv_10min_0_west_U20_max_Q_Drive_North = Sonic_1_vstd_10min_0_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Sonic_1_wmean_10min_0_west_U20_max_Q_Drive_North = Sonic_1_w_10min_0_west_U20_max_Q_Drive_North.mean()
Sonic_1_wstd_10min_0_west_U20_max_Q_Drive_North = Sonic_1_w_10min_0_west_U20_max_Q_Drive_North.std()
Sonic_1_Iw_10min_0_west_U20_max_Q_Drive_North = Sonic_1_wstd_10min_0_west_U20_max_Q_Drive_North/abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Sonic_1_tmean_10min_0_west_U20_max_Q_Drive_North = Sonic_1_t_10min_0_west_U20_max_Q_Drive_North.mean()
Sonic_1_tstd_10min_0_west_U20_max_Q_Drive_North = Sonic_1_t_10min_0_west_U20_max_Q_Drive_North.std()

U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_u_10min_0_west_U20_max_Q_Drive_North)
U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) 
V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_v_10min_0_west_U20_max_Q_Drive_North)
V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) 
W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_w_10min_0_west_U20_max_Q_Drive_North)
W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) 
t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = pd.Series(Sonic_1_t_10min_0_west_U20_max_Q_Drive_North)
t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.isna()==False] = scipy.signal.detrend(t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) 

Sonic_1_uv_10min_0_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean()*V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean());
Sonic_1_vw_10min_0_west_U20_max_Q_Drive_North = (V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North).mean()-(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean());
Sonic_1_uw_10min_0_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North).mean()-(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean()*W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean());
Sonic_1_wT_10min_0_west_U20_max_Q_Drive_North = (W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North).mean()-(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean()*t_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.mean());

utau_10min_0_west_U20_max_Q_Drive_North = (Sonic_1_uw_10min_0_west_U20_max_Q_Drive_North**2+Sonic_1_vw_10min_0_west_U20_max_Q_Drive_North**2)**(1/4) 
L_10min_0_west_U20_max_Q_Drive_North = -1*(utau_10min_0_west_U20_max_Q_Drive_North**3)/(0.4*(9.81/(Sonic_1_tmean_10min_0_west_U20_max_Q_Drive_North+273.15))*Sonic_1_wT_10min_0_west_U20_max_Q_Drive_North)
zL_10min_0_west_U20_max_Q_Drive_North = heights[0]/L_10min_0_west_U20_max_Q_Drive_North
Sonic_1_uprimewprime_10min_0_west_U20_max_Q_Drive_North = (U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)

autocorr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = np.correlate(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorr_Sonic_1_10min_0_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) * np.dot(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) + 1, len(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))
Y = (lags, autocorr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)
Lux_10min_0_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Lux_10min_0_west_U20_max_Q_Drive_North = Lux_10min_0_west_U20_max_Q_Drive_North[Lux_10min_0_west_U20_max_Q_Drive_North>0]

autocorrv_Sonic_1_10min_0_west_U20_max_Q_Drive_North = np.correlate(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrv_Sonic_1_10min_0_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) * np.dot(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsv = np.arange(-len(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) + 1, len(V_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsv, autocorrv_Sonic_1_10min_0_west_U20_max_Q_Drive_North)
Lvx_10min_0_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Lvx_10min_0_west_U20_max_Q_Drive_North = Lvx_10min_0_west_U20_max_Q_Drive_North[Lvx_10min_0_west_U20_max_Q_Drive_North>0]

autocorrw_Sonic_1_10min_0_west_U20_max_Q_Drive_North = np.correlate(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), mode='full') 
autocorrw_Sonic_1_10min_0_west_U20_max_Q_Drive_North /= np.sqrt(np.dot(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) * np.dot(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))  # Normalize the result
lagsw = np.arange(-len(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()) + 1, len(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna()))
Y = (lagsw, autocorrw_Sonic_1_10min_0_west_U20_max_Q_Drive_North)
Lwx_10min_0_west_U20_max_Q_Drive_North = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North)
Lwx_10min_0_west_U20_max_Q_Drive_North = Lwx_10min_0_west_U20_max_Q_Drive_North[Lwx_10min_0_west_U20_max_Q_Drive_North>0]

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

overlap = 0
nblock = len(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)
win = np.hamming(math.floor(nblock/10))

f_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North, Pxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = welch(U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = f_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North
nPxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = (f_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*Pxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)/Sonic_1_ustd_10min_0_west_U20_max_Q_Drive_North**2            
      
f_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North, Pxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = welch(W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = f_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*heights[0]/Sonic_1_umean_10min_0_west_U20_max_Q_Drive_North
nPxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = (f_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North*Pxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)/Sonic_1_wstd_10min_0_west_U20_max_Q_Drive_North**2
             
# Smooth high frequency region

index_highfreq_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = list(np.where([abs(nf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = nPxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[index_highfreq_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)]
nPxxf_smooth_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North,200)
nPxxf_mod_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = [nPxxf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0:index_highfreq_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North]

index_highfreq_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = list(np.where([abs(nf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)>0.3]))
nPxxf_smooth_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = nPxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[index_highfreq_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0][0]:len(nPxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North)]
nPxxf_smooth_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = runningMeanFast(nPxxf_smooth_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North,200)
nPxxf_mod_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North = [nPxxf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0:index_highfreq_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0][0]-1],nPxxf_smooth_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North]

    plt.figure()
    plt.subplot(1, 2, 1)
    plt.loglog(abs(nf_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_U_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[1], label='2.23m')                    
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_u/\sigma_u$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()
    
    plt.subplot(1, 2, 2)
    plt.loglog(abs(nf_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[0:len(nPxxf_mod_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[1])]), nPxxf_mod_W_corr_Sonic_1_10min_0_west_U20_max_Q_Drive_North[1], label='2.23m')                   
    plt.legend(loc='lower right',fontsize=8)
    plt.xlabel("$fz/U$")
    plt.ylabel("$fS_w/\sigma_w$")
    plt.title('inflow (west)')
    plt.xlim(10e-3, 10e0)
    plt.ylim(10e-4, 5*10e-2)
    plt.show()





import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import DateFormatter

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Drag_force[index_10min_0_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max drive torque (tilt = 0 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 10)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Lift_force[index_10min_0_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-5, 10)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Q_Drive_North[index_10min_0_west_U20_max_Q_Drive_North,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max drive torque (tilt = 0 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-10, 5)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_0_west_U20_max_Q_Drive_North,Panel_defl_mid[index_10min_0_west_U20_max_Q_Drive_North,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-5, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_panel_defl_mid,Drag_force[index_10min_0_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Drag force (kN)')
plt.title('Max panel deflection (tilt = 0 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-5, 10)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_0_west_U20_max_panel_defl_mid,Lift_force[index_10min_0_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Lift force west')
ax2.set_ylabel('Lift force (kN)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-5, 10)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_panel_defl_mid,Q_Drive_North[index_10min_0_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Torque drive north west')
plt.ylabel('Torque (kNm)')
plt.title('Max panel deflection (tilt = 0 deg)')
plt.legend(loc='lower left',fontsize=10)
ax1.set_ylim(-10, 5)    
ax2 = ax1.twinx()
ax2.plot(time_series_10min_0_west_U20_max_panel_defl_mid,Panel_defl_mid[index_10min_0_west_U20_max_panel_defl_mid,:],alpha=0.5,color='red',label='Panel deflection mid west')
ax2.set_ylabel('Panel deflection (mm)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(-5, 20)    
plt.legend(loc='upper left',fontsize=10)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d, %H:%M'))
#plt.gcf().autofmt_xdate() # Makes dates more readable
plt.tight_layout()
plt.show()


fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.plot(time_series_10min_0_west_U20_max_panel_defl_mid,Tracker_angle_drive[index_10min_0_west_U20_max_panel_defl_mid,:],alpha=0.5,label='Drag force west')
plt.ylabel('Tilt angle (deg)')
plt.title('Max panel deflection (tilt = 0 deg)')



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Q_Drive_North_0_west_U20,label='Torque drive north U20')
plt.plot(Normal_force_0_west_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_0_west_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Q_Drive_North_0_west_U20, bins=np.arange(-10, 6, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_0_west_U20))/len(Pier_bending_0_west_U20), density=False,alpha=0.5,label='Torque drive north U20 west')
plt.hist(Normal_force_0_west_U20, bins=np.arange(-10, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='Normal force U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_0_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_0_west_U20))/len(Q_Drive_North_0_west_U20), density=False,alpha=0.5,label='Drive north U20 west')
plt.hist(Q_Drive_South_0_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_0_west_U20))/len(Q_Drive_South_0_west_U20), density=False,alpha=0.3,label='Drive south U20 west')
plt.hist(Q_South_End_0_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_0_west_U20))/len(Q_South_End_0_west_U20), density=False,alpha=0.3,label='South end U20 west')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 west')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()


# Estimate normal force from pier bending moment at 0 deg
tilt = 0      # tilt angle (northwest side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)
d = 1.236	# distance of aerodynamic center from central horizontal axis of panel

import numpy as np
import math

index_northwest_U20 = np.where((Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20))[1]
Tracker_angle_drive_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20)]
Pier_bending_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20)]

Tracker_angle_0_northwest_U20 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Windspeed_0_northwest_U20 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Pier_bending_0_northwest_U20 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Q_Drive_North_0_northwest_U20 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_Drive_South_0_northwest_U20 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_South_End_0_northwest_U20 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Normal_force_0_northwest_U20 = Q_Drive_North_0_northwest_U20/d

Panel_defl_mid_0_northwest_U20 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Panel_defl_quart_0_northwest_U20 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 280) & (Sonic_1_WindDirection_vector < 295) & (Sonic_1_3DWindSpeed_vector > 20) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Normal_force_north_0_northwest_U20 = Q_Drive_North_0_northwest_U20/(0.3*4.12)
Normal_force_south_0_northwest_U20 = Q_Drive_South_0_northwest_U20/(0.3*4.12)
Normal_force_south_end_0_northwest_U20 = Q_South_End_0_northwest_U20/(0.3*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_0_northwest_U20 = (1000*Normal_force_north_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_north)
Normal_force_A_south_coefficient_0_northwest_U20 = (1000*Normal_force_south_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_south)
Normal_force_A_south_end_coefficient_0_northwest_U20 = (1000*Normal_force_south_end_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_south_end)

Drag_coefficient_north_0_northwest_U20 = Normal_force_A_north_coefficient_0_northwest_U20*np.sin(np.radians(0))
Lift_coefficient_north_0_northwest_U20 = Normal_force_A_north_coefficient_0_northwest_U20*np.cos(np.radians(0))
Drag_coefficient_south_0_northwest_U20 = Normal_force_A_south_coefficient_0_northwest_U20*np.sin(np.radians(0))
Lift_coefficient_south_0_northwest_U20 = Normal_force_A_south_coefficient_0_northwest_U20*np.cos(np.radians(0))
Drag_coefficient_south_end_0_northwest_U20 = Normal_force_A_south_end_coefficient_0_northwest_U20*np.sin(np.radians(0))
Lift_coefficient_south_end_0_northwest_U20 = Normal_force_A_south_end_coefficient_0_northwest_U20*np.cos(np.radians(0))

Drag_coefficient_north_mean_0_northwest_U20 = np.mean(Drag_coefficient_north_0_northwest_U20)
Drag_coefficient_north_std_0_northwest_U20 = np.std(Drag_coefficient_north_0_northwest_U20)
Drag_coefficient_north_peak_0_northwest_U20 = Drag_coefficient_north_mean_0_northwest_U20+3*Drag_coefficient_north_std_0_northwest_U20*np.sign(Drag_coefficient_north_mean_0_northwest_U20)
Lift_coefficient_north_mean_0_northwest_U20 = np.mean(Lift_coefficient_north_0_northwest_U20)
Lift_coefficient_north_std_0_northwest_U20 = np.std(Lift_coefficient_north_0_northwest_U20)
Lift_coefficient_north_peak_0_northwest_U20 = Lift_coefficient_north_mean_0_northwest_U20+3*Lift_coefficient_north_std_0_northwest_U20*np.sign(Lift_coefficient_north_mean_0_northwest_U20)

Drag_coefficient_south_mean_0_northwest_U20 = np.mean(Drag_coefficient_south_0_northwest_U20)
Drag_coefficient_south_std_0_northwest_U20 = np.std(Drag_coefficient_south_0_northwest_U20)
Drag_coefficient_south_peak_0_northwest_U20 = Drag_coefficient_south_mean_0_northwest_U20+3*Drag_coefficient_south_std_0_northwest_U20*np.sign(Drag_coefficient_south_mean_0_northwest_U20)
Lift_coefficient_south_mean_0_northwest_U20 = np.mean(Lift_coefficient_south_0_northwest_U20)
Lift_coefficient_south_std_0_northwest_U20 = np.std(Lift_coefficient_south_0_northwest_U20)
Lift_coefficient_south_peak_0_northwest_U20 = Lift_coefficient_south_mean_0_northwest_U20+3*Lift_coefficient_south_std_0_northwest_U20*np.sign(Lift_coefficient_south_mean_0_northwest_U20)

Normal_force_coefficient_0_northwest_U20 = (1000*Normal_force_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2)
Normal_force_coefficient_mean_0_northwest_U20 = np.mean(Normal_force_coefficient_0_northwest_U20)
Normal_force_coefficient_std_0_northwest_U20 = np.std(Normal_force_coefficient_0_northwest_U20)
Normal_force_coefficient_max_0_northwest_U20 = np.max(Normal_force_coefficient_0_northwest_U20)
Normal_force_coefficient_min_0_northwest_U20 = np.min(Normal_force_coefficient_0_northwest_U20)

Torque_Drive_North_coefficient_0_northwest_U20 = (1000*Q_Drive_North_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_north*4.12)
Torque_Drive_South_coefficient_0_northwest_U20 = (1000*Q_Drive_South_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_south*4.12)
Torque_South_End_coefficient_0_northwest_U20 = (1000*Q_South_End_0_northwest_U20)/(0.5*1*(Windspeed_0_northwest_U20)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_0_northwest_U20 = np.mean(Torque_Drive_North_coefficient_0_northwest_U20)
Torque_Drive_North_coefficient_std_0_northwest_U20 = np.std(Torque_Drive_North_coefficient_0_northwest_U20)
Torque_Drive_North_coefficient_peak_0_northwest_U20 = Torque_Drive_North_coefficient_mean_0_northwest_U20+3*Torque_Drive_North_coefficient_std_0_northwest_U20*np.sign(Torque_Drive_North_coefficient_mean_0_northwest_U20)

Torque_Drive_South_coefficient_mean_0_northwest_U20 = np.mean(Torque_Drive_South_coefficient_0_northwest_U20)
Torque_Drive_South_coefficient_std_0_northwest_U20 = np.std(Torque_Drive_South_coefficient_0_northwest_U20)
Torque_Drive_South_coefficient_peak_0_northwest_U20 = Torque_Drive_South_coefficient_mean_0_northwest_U20+3*Torque_Drive_South_coefficient_std_0_northwest_U20*np.sign(Torque_Drive_South_coefficient_mean_0_northwest_U20)

Panel_defl_mid_mean_0_northwest_U20 = np.mean(Panel_defl_mid_0_northwest_U20)
Panel_defl_mid_std_0_northwest_U20 = np.std(Panel_defl_mid_0_northwest_U20)
Panel_defl_mid_peak_0_northwest_U20 = Panel_defl_mid_mean_0_northwest_U20+3*Panel_defl_mid_std_0_northwest_U20*np.sign(Panel_defl_mid_mean_0_northwest_U20)

Panel_defl_quart_mean_0_northwest_U20 = np.mean(Panel_defl_quart_0_northwest_U20)
Panel_defl_quart_std_0_northwest_U20 = np.std(Panel_defl_quart_0_northwest_U20)
Panel_defl_quart_peak_0_northwest_U20 = Panel_defl_quart_mean_0_northwest_U20+3*Panel_defl_quart_std_0_northwest_U20*np.sign(Panel_defl_quart_mean_0_northwest_U20)



fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Q_Drive_North_0_northwest_U20,label='Torque drive north U20')
plt.plot(Normal_force_0_northwest_U20,label='Normal force U20')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-10, 10)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_0_northwest_U20, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Q_Drive_North_0_northwest_U20, bins=np.arange(-10, 6, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_0_northwest_U20))/len(Pier_bending_0_northwest_U20), density=False,alpha=0.5,label='Torque drive north U20 northwest')
plt.hist(Normal_force_0_northwest_U20, bins=np.arange(-10, 6, 0.1), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='Normal force U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_0_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_North_0_northwest_U20))/len(Q_Drive_North_0_northwest_U20), density=False,alpha=0.5,label='Drive north U20 northwest')
plt.hist(Q_Drive_South_0_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_Drive_South_0_northwest_U20))/len(Q_Drive_South_0_northwest_U20), density=False,alpha=0.3,label='Drive south U20 northwest')
plt.hist(Q_South_End_0_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Q_South_End_0_northwest_U20))/len(Q_South_End_0_northwest_U20), density=False,alpha=0.3,label='South end U20 northwest')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U20 northwest')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper left',fontsize=10)
plt.show()



# Estimate normal force from drive torque at 0 deg
tilt = 0      # tilt angle (east side of array pointing up is positive)
H = 2           # vertical distance from bending bridge to drive/torque tube (center height of panel)
d = 1.236	# distance of aerodynamic center from central horizontal axis of panel

import numpy as np
import math

index_east_U10 = np.where((Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10))[1]
Tracker_angle_drive_east_U10 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10)]
Pier_bending_east_U10 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10)]

Tracker_angle_0_east_U10 = Tracker_angle_drive_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Windspeed_0_east_U10 = Sonic_1_3DWindSpeed_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Pier_bending_0_east_U10 = Pier_bending_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Q_Drive_North_0_east_U10 = Q_Drive_North_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_Drive_South_0_east_U10 = Q_Drive_South_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Q_South_End_0_east_U10 = Q_South_End_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Normal_force_0_east_U10 = Q_Drive_North_0_east_U10/d

Panel_defl_mid_0_east_U10 = Panel_defl_mid_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]
Panel_defl_quart_0_east_U10 = Panel_defl_quart_vector[(Sonic_1_WindDirection_vector > 70) & (Sonic_1_WindDirection_vector < 110) & (Sonic_1_3DWindSpeed_vector > 10) & (Tracker_angle_drive_vector < 3) & (Tracker_angle_drive_vector > -3)]

Normal_force_north_0_east_U10 = Q_Drive_North_0_east_U10/(0.3*4.12)
Normal_force_south_0_east_U10 = Q_Drive_South_0_east_U10/(0.3*4.12)
Normal_force_south_end_0_east_U10 = Q_South_End_0_east_U10/(0.3*4.12)

A_north = (6.3+6.3)*4.12
A_south = (5.1+4.1+1.85)*4.12
A_south_end = 7.26*4.12

Normal_force_A_north_coefficient_0_east_U10 = (1000*Normal_force_north_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_north)
Normal_force_A_south_coefficient_0_east_U10 = (1000*Normal_force_south_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_south)
Normal_force_A_south_end_coefficient_0_east_U10 = (1000*Normal_force_south_end_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_south_end)

Drag_coefficient_north_0_east_U10 = Normal_force_A_north_coefficient_0_east_U10*np.sin(np.radians(0))
Lift_coefficient_north_0_east_U10 = Normal_force_A_north_coefficient_0_east_U10*np.cos(np.radians(0))
Drag_coefficient_south_0_east_U10 = Normal_force_A_south_coefficient_0_east_U10*np.sin(np.radians(0))
Lift_coefficient_south_0_east_U10 = Normal_force_A_south_coefficient_0_east_U10*np.cos(np.radians(0))
Drag_coefficient_south_end_0_east_U10 = Normal_force_A_south_end_coefficient_0_east_U10*np.sin(np.radians(0))
Lift_coefficient_south_end_0_east_U10 = Normal_force_A_south_end_coefficient_0_east_U10*np.cos(np.radians(0))

Drag_coefficient_north_mean_0_east_U10 = np.mean(Drag_coefficient_north_0_east_U10)
Drag_coefficient_north_std_0_east_U10 = np.std(Drag_coefficient_north_0_east_U10)
Drag_coefficient_north_peak_0_east_U10 = Drag_coefficient_north_mean_0_east_U10+3*Drag_coefficient_north_std_0_east_U10*np.sign(Drag_coefficient_north_mean_0_east_U10)
Lift_coefficient_north_mean_0_east_U10 = np.mean(Lift_coefficient_north_0_east_U10)
Lift_coefficient_north_std_0_east_U10 = np.std(Lift_coefficient_north_0_east_U10)
Lift_coefficient_north_peak_0_east_U10 = Lift_coefficient_north_mean_0_east_U10+3*Lift_coefficient_north_std_0_east_U10*np.sign(Lift_coefficient_north_mean_0_east_U10)

Drag_coefficient_south_mean_0_east_U10 = np.mean(Drag_coefficient_south_0_east_U10)
Drag_coefficient_south_std_0_east_U10 = np.std(Drag_coefficient_south_0_east_U10)
Drag_coefficient_south_peak_0_east_U10 = Drag_coefficient_south_mean_0_east_U10+3*Drag_coefficient_south_std_0_east_U10*np.sign(Drag_coefficient_south_mean_0_east_U10)
Lift_coefficient_south_mean_0_east_U10 = np.mean(Lift_coefficient_south_0_east_U10)
Lift_coefficient_south_std_0_east_U10 = np.std(Lift_coefficient_south_0_east_U10)
Lift_coefficient_south_peak_0_east_U10 = Lift_coefficient_south_mean_0_east_U10+3*Lift_coefficient_south_std_0_east_U10*np.sign(Lift_coefficient_south_mean_0_east_U10)

Normal_force_coefficient_0_east_U10 = (1000*Normal_force_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2)
Normal_force_coefficient_mean_0_east_U10 = np.mean(Normal_force_coefficient_0_east_U10)
Normal_force_coefficient_std_0_east_U10 = np.std(Normal_force_coefficient_0_east_U10)
Normal_force_coefficient_max_0_east_U10 = np.max(Normal_force_coefficient_0_east_U10)
Normal_force_coefficient_min_0_east_U10 = np.min(Normal_force_coefficient_0_east_U10)

Torque_Drive_North_coefficient_0_east_U10 = (1000*Q_Drive_North_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_north*4.12)
Torque_Drive_South_coefficient_0_east_U10 = (1000*Q_Drive_South_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_south*4.12)
Torque_South_End_coefficient_0_east_U10 = (1000*Q_South_End_0_east_U10)/(0.5*1*(Windspeed_0_east_U10)**2*A_south_end*4.12)

Torque_Drive_North_coefficient_mean_0_east_U10 = np.mean(Torque_Drive_North_coefficient_0_east_U10)
Torque_Drive_North_coefficient_std_0_east_U10 = np.std(Torque_Drive_North_coefficient_0_east_U10)
Torque_Drive_North_coefficient_peak_0_east_U10 = Torque_Drive_North_coefficient_mean_0_east_U10+3*Torque_Drive_North_coefficient_std_0_east_U10*np.sign(Torque_Drive_North_coefficient_mean_0_east_U10)

Torque_Drive_South_coefficient_mean_0_east_U10 = np.mean(Torque_Drive_South_coefficient_0_east_U10)
Torque_Drive_South_coefficient_std_0_east_U10 = np.std(Torque_Drive_South_coefficient_0_east_U10)
Torque_Drive_South_coefficient_peak_0_east_U10 = Torque_Drive_South_coefficient_mean_0_east_U10+3*Torque_Drive_South_coefficient_std_0_east_U10*np.sign(Torque_Drive_South_coefficient_mean_0_east_U10)

Panel_defl_mid_mean_0_east_U10 = np.mean(Panel_defl_mid_0_east_U10)
Panel_defl_mid_std_0_east_U10 = np.std(Panel_defl_mid_0_east_U10)
Panel_defl_mid_peak_0_east_U10 = Panel_defl_mid_mean_0_east_U10+3*Panel_defl_mid_std_0_east_U10*np.sign(Panel_defl_mid_mean_0_east_U10)

Panel_defl_quart_mean_0_east_U10 = np.mean(Panel_defl_quart_0_east_U10)
Panel_defl_quart_std_0_east_U10 = np.std(Panel_defl_quart_0_east_U10)
Panel_defl_quart_peak_0_east_U10 = Panel_defl_quart_mean_0_east_U10+3*Panel_defl_quart_std_0_east_U10*np.sign(Panel_defl_quart_mean_0_east_U10)




fig = plt.figure()
ax1 = fig.add_subplot(111)
plt.plot(Q_Drive_North_0_east_U10,label='Torque drive north U10')
plt.plot(Normal_force_0_east_U10,label='Normal force U10')
plt.ylabel('Moment (kNm), Force (kN)')
plt.title('DuraMAT')
plt.legend(loc='upper left',fontsize=10)
ax1.set_ylim(-1, 1)    
ax2 = ax1.twinx()
ax2.plot(Windspeed_0_east_U10, color='red')
ax2.set_ylabel('Wind speed (m/s)', color='red')
ax2.tick_params(axis='y', labelcolor='red')
#plt.xlim(0, 60)     
#plt.xticks([0,15,30,45,60])
ax2.set_ylim(20, 50)    

plt.figure()
plt.hist(Q_Drive_North_0_east_U10, bins=np.arange(-0.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Pier_bending_0_east_U10))/len(Pier_bending_0_east_U10), density=False,alpha=0.5,label='Torque drive north U10 east')
plt.hist(Normal_force_0_east_U10, bins=np.arange(-0.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='Normal force U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Moment (kNm), Force (kN)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 east')
#plt.xticks([-6,-4,-2,0,2,4,6])
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Q_Drive_North_0_east_U10, bins=np.arange(-0.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_North_0_east_U10))/len(Q_Drive_North_0_east_U10), density=False,alpha=0.5,label='Drive north U10 east')
plt.hist(Q_Drive_South_0_east_U10, bins=np.arange(-0.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Q_Drive_South_0_east_U10))/len(Q_Drive_South_0_east_U10), density=False,alpha=0.3,label='Drive south U10 east')
plt.hist(Q_South_End_0_east_U10, bins=np.arange(-0.5, 0.5, 0.01), edgecolor='none',weights=np.ones(len(Q_South_End_0_east_U10))/len(Q_South_End_0_east_U10), density=False,alpha=0.3,label='South end U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Torque (kNm)')
plt.ylabel('Frequency')
plt.title('DuraMAT U10 east')
#plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_mid_0_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_0_west_U20))/len(Panel_defl_mid_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_mid_0_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_0_northwest_U20))/len(Panel_defl_mid_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_mid_0_east_U10, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_mid_0_east_U10))/len(Panel_defl_mid_0_east_U10), density=False,alpha=0.3,label='U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection mid (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.ylim(0,0.1)
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Panel_defl_quart_0_west_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_0_west_U20))/len(Panel_defl_quart_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Panel_defl_quart_0_northwest_U20, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_0_northwest_U20))/len(Panel_defl_quart_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Panel_defl_quart_0_east_U10, bins=np.arange(-10, 10, 0.1), edgecolor='none',weights=np.ones(len(Panel_defl_quart_0_east_U10))/len(Panel_defl_quart_0_east_U10), density=False,alpha=0.3,label='U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('Panel deflection quart (mm)')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-10,-8,-6,-4,-2,0,2,4,6,8,10])
plt.ylim(0,0.1)
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_north_coefficient_0_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_north_coefficient_0_northwest_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_north_coefficient_0_east_U10, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='U10 east')
plt.xlabel('North net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-1,-0.5,0,0.5,1])
plt.ylim(0, 0.06)  
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_coefficient_0_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_coefficient_0_northwest_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_coefficient_0_east_U10, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='U10 east')
plt.xlabel('South net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-1,-0.5,0,0.5,1])
plt.ylim(0, 0.06)  
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Normal_force_A_south_end_coefficient_0_west_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Normal_force_A_south_end_coefficient_0_northwest_U20, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_0_northwest_U20))/len(Normal_force_south_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Normal_force_A_south_end_coefficient_0_east_U10, bins=np.arange(-1, 1, 0.01), edgecolor='none',weights=np.ones(len(Normal_force_south_end_0_east_U10))/len(Normal_force_south_end_0_east_U10), density=False,alpha=0.3,label='U10 east')
plt.xlabel('South end net normal force coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-1,-0.5,0,0.5,1])
plt.ylim(0, 0.06)  
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_North_coefficient_0_west_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_North_coefficient_0_northwest_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_North_coefficient_0_east_U10, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('North drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.2,-0.1,0,0.1,0.2])
plt.ylim(0, 0.04)  
plt.legend(loc='upper right',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_Drive_South_coefficient_0_west_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_Drive_South_coefficient_0_northwest_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_Drive_South_coefficient_0_east_U10, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.2,-0.1,0,0.1,0.2])
plt.ylim(0, 0.04)  
plt.legend(loc='upper left',fontsize=10)
plt.show()

plt.figure()
plt.hist(Torque_South_End_coefficient_0_west_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_west_U20))/len(Normal_force_0_west_U20), density=False,alpha=0.3,label='U20 west')
plt.hist(Torque_South_End_coefficient_0_northwest_U20, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_northwest_U20))/len(Normal_force_0_northwest_U20), density=False,alpha=0.3,label='U20 northwest')
plt.hist(Torque_South_End_coefficient_0_east_U10, bins=np.arange(-0.2, 0.2, 0.001), edgecolor='none',weights=np.ones(len(Normal_force_0_east_U10))/len(Normal_force_0_east_U10), density=False,alpha=0.3,label='U10 east')
#plt.plot(x,pdf, color='red',label='H1 Axial (Weibull)')
plt.xlabel('South end drive torque coefficient')
plt.ylabel('Frequency')
plt.title('DuraMAT')
plt.xticks([-0.2,-0.1,0,0.1,0.2])
plt.ylim(0, 0.04)  
plt.legend(loc='upper left',fontsize=10)
plt.show()





import numpy as np

def wind_components(speed, elevation, direction):
    """
    Converts wind speed, elevation, and direction to u, v, w components.

    Args:
        speed (float or array-like): Wind speed in m/s.
        elevation (float or array-like): Elevation angle in degrees.
        direction (float or array-like): Wind direction in degrees (meteorological convention, 
                                         where 0/360 is North, 90 is East, 180 is South, and 270 is West).

    Returns:
        tuple: A tuple containing u, v, and w components as numpy arrays.
               u: Eastward wind component (m/s)
               v: Northward wind component (m/s)
               w: Vertical wind component (m/s)
    """

    rad_elevation = np.radians(elevation)
    rad_direction = np.radians(direction)

    # Calculate u, v, w components
    u = speed * np.cos(rad_elevation) * np.sin(rad_direction)
    v = speed * np.cos(rad_elevation) * np.cos(rad_direction)
    w = speed * np.sin(rad_elevation)

    return u, v, w

labview_timestamp = data.get("LabVIEW_Timestamp")
labview_timestamp = list(labview_timestamp.values())
labview_timestamp = labview_timestamp[13]
labview_timestamp_int = int(labview_timestamp[0])

from datetime import datetime, timedelta

def labview_timestamp_to_utc(labview_timestamp):
    """Converts a LabVIEW timestamp to a UTC datetime object.

    Args:
        labview_timestamp: The LabVIEW timestamp value (seconds since 1904-01-01 UTC).

    Returns:
        A datetime object representing the corresponding UTC time.
    """
    labview_epoch = datetime(1904, 1, 1)
    utc_datetime = labview_epoch + timedelta(seconds=labview_timestamp)
    return utc_datetime

utc_datetime = labview_timestamp_to_utc(labview_timestamp_int)

# Convert time zone to local (Dataframe)
#Denver_tz = pytz.timezone('America/Denver')
# Assuming 'index' of DataFrames is already in UTC
#data.index = data.index.tz_localize('UTC').tz_convert(Denver_tz)

Sonic_1_WS = data.get("Sonic_1_3DWindSpeed")
Sonic_1_WS = list(Sonic_1_WS.values())
Sonic_1_WS = Sonic_1_WS[0]
Sonic_2_WS = data.get("Sonic_2_3DWindSpeed")
Sonic_2_WS = list(Sonic_2_WS.values())
Sonic_2_WS = Sonic_2_WS[0]
Sonic_3_WS = data.get("Sonic_3_3DWindSpeed")
Sonic_3_WS = list(Sonic_3_WS.values())
Sonic_3_WS = Sonic_3_WS[0]

Sonic_1_WD = data.get("Sonic_1_WindDirection")
Sonic_1_WD = list(Sonic_1_WD.values())
Sonic_1_WD = Sonic_1_WD[0]
Sonic_2_WD = data.get("Sonic_2_WindDirection")
Sonic_2_WD = list(Sonic_2_WD.values())
Sonic_2_WD = Sonic_2_WD[0]
Sonic_3_WD = data.get("Sonic_3_WindDirection")
Sonic_3_WD = list(Sonic_3_WD.values())
Sonic_3_WD = Sonic_3_WD[0]

Sonic_1_Elevation = data.get("Sonic_1_Elevation")
Sonic_1_Elevation = list(Sonic_1_Elevation.values())
Sonic_1_Elevation = Sonic_1_Elevation[0]
Sonic_2_Elevation = data.get("Sonic_2_Elevation")
Sonic_2_Elevation = list(Sonic_2_Elevation.values())
Sonic_2_Elevation = Sonic_2_Elevation[0]
Sonic_3_Elevation = data.get("Sonic_3_Elevation")
Sonic_3_Elevation = list(Sonic_3_Elevation.values())
Sonic_3_Elevation = Sonic_3_Elevation[0]

Sonic_1_Temperature = data.get("Sonic_1_Temperature")
Sonic_1_Temperature = list(Sonic_1_Temperature.values())
Sonic_1_Temperature = Sonic_1_Temperature[0]

Sonic_1_u, Sonic_1_v, Sonic_1_w = wind_components(Sonic_1_WS, Sonic_1_Elevation, Sonic_1_WD)
Sonic_2_u, Sonic_2_v, Sonic_2_w = wind_components(Sonic_2_WS, Sonic_2_Elevation, Sonic_2_WD)
Sonic_3_u, Sonic_3_v, Sonic_3_w = wind_components(Sonic_3_WS, Sonic_3_Elevation, Sonic_3_WD)

Sonic_1_Umag = (Sonic_1_u**2+Sonic_1_v**2)**0.5
Sonic_2_Umag = (Sonic_2_u**2+Sonic_2_v**2)**0.5
Sonic_3_Umag = (Sonic_3_u**2+Sonic_3_v**2)**0.5

Sonic_1_Umagmean = Sonic_1_Umag.mean()
Sonic_2_Umagmean = Sonic_2_Umag.mean()
Sonic_3_Umagmean = Sonic_3_Umag.mean()

Sonic_1_WDmean = Sonic_1_WD.mean()
Sonic_2_WDmean = Sonic_2_WD.mean()
Sonic_3_WDmean = Sonic_3_WD.mean()

Sonic_1_u_std = np.std(Sonic_1_u)
Sonic_2_u_std = np.std(Sonic_2_u)
Sonic_3_u_std = np.std(Sonic_3_u)

Sonic_1_v_std = np.std(Sonic_1_v)
Sonic_2_v_std = np.std(Sonic_2_v)
Sonic_3_v_std = np.std(Sonic_3_v)

Sonic_1_w_std = np.std(Sonic_1_w)
Sonic_2_w_std = np.std(Sonic_2_w)
Sonic_3_w_std = np.std(Sonic_3_w)

Sonic_1_Iu = Sonic_1_u_std/Sonic_1_Umagmean
Sonic_2_Iu = Sonic_2_u_std/Sonic_2_Umagmean
Sonic_3_Iu = Sonic_3_u_std/Sonic_3_Umagmean

Sonic_1_Iv = Sonic_1_v_std/Sonic_1_Umagmean
Sonic_2_Iv = Sonic_2_v_std/Sonic_2_Umagmean
Sonic_3_Iv = Sonic_3_v_std/Sonic_3_Umagmean

Sonic_1_Iw = Sonic_1_w_std/Sonic_1_Umagmean
Sonic_2_Iw = Sonic_2_w_std/Sonic_2_Umagmean
Sonic_3_Iw = Sonic_3_w_std/Sonic_3_Umagmean


# Array downsampling

import pandas as pd
import numpy as np
from scipy.signal import resample

# Original sampling rate
original_fs = 50  # Hz

# Desired sampling rate
new_fs = 20  # Hz

# Time vector
duration = 600  # seconds
num_samples = original_fs * duration
time = np.linspace(0, duration, num_samples, endpoint=False)

# Calculate the new number of samples
new_num_samples = int(new_fs * duration)

# New time vector for the resampled signals
new_time = np.linspace(0, duration, new_num_samples, endpoint=False)

# Sonic heights and resampled frequency
heights = [2.23,2.23,2.26] 
fs = 20

# Resample signals
Sonic_1_u_20Hz = resample(Sonic_1_u, new_num_samples)
Sonic_2_u_20Hz = resample(Sonic_2_u, new_num_samples)
Sonic_3_u_20Hz = resample(Sonic_3_u, new_num_samples)

Sonic_1_v_20Hz = resample(Sonic_1_v, new_num_samples)
Sonic_2_v_20Hz = resample(Sonic_2_v, new_num_samples)
Sonic_3_v_20Hz = resample(Sonic_3_v, new_num_samples)

Sonic_1_w_20Hz = resample(Sonic_1_w, new_num_samples)
Sonic_2_w_20Hz = resample(Sonic_2_w, new_num_samples)
Sonic_3_w_20Hz = resample(Sonic_3_w, new_num_samples)

Sonic_1_Temperature_20Hz = resample(Sonic_1_Temperature, new_num_samples)

Sonic_1_WD_20Hz = resample(Sonic_1_WD, new_num_samples)
Sonic_2_WD_20Hz = resample(Sonic_2_WD, new_num_samples)
Sonic_3_WD_20Hz = resample(Sonic_3_WD, new_num_samples)

Sonic_1_Umag_20Hz = (Sonic_1_u_20Hz**2+Sonic_1_v_20Hz**2)**0.5
Sonic_2_Umag_20Hz = (Sonic_2_u_20Hz**2+Sonic_2_v_20Hz**2)**0.5
Sonic_3_Umag_20Hz = (Sonic_3_u_20Hz**2+Sonic_3_v_20Hz**2)**0.5

Sonic_1_Tmean_20Hz = Sonic_1_Temperature_20Hz.mean()

Sonic_1_Umean_20Hz = Sonic_1_u_20Hz.mean()
Sonic_2_Umean_20Hz = Sonic_2_u_20Hz.mean()
Sonic_3_Umean_20Hz = Sonic_3_u_20Hz.mean()

Sonic_1_Umagmean_20Hz = Sonic_1_Umag_20Hz.mean()
Sonic_2_Umagmean_20Hz = Sonic_2_Umag_20Hz.mean()
Sonic_3_Umagmean_20Hz = Sonic_3_Umag_20Hz.mean()

Sonic_1_WDmean_20Hz = Sonic_1_WD_20Hz.mean()
Sonic_2_WDmean_20Hz = Sonic_2_WD_20Hz.mean()
Sonic_3_WDmean_20Hz = Sonic_3_WD_20Hz.mean()

Sonic_1_u_std_20Hz = np.std(Sonic_1_u_20Hz)
Sonic_2_u_std_20Hz = np.std(Sonic_2_u_20Hz)
Sonic_3_u_std_20Hz = np.std(Sonic_3_u_20Hz)

Sonic_1_v_std_20Hz = np.std(Sonic_1_v_20Hz)
Sonic_2_v_std_20Hz = np.std(Sonic_2_v_20Hz)
Sonic_3_v_std_20Hz = np.std(Sonic_3_v_20Hz)

Sonic_1_w_std_20Hz = np.std(Sonic_1_w_20Hz)
Sonic_2_w_std_20Hz = np.std(Sonic_2_w_20Hz)
Sonic_3_w_std_20Hz = np.std(Sonic_3_w_20Hz)

Sonic_1_Iu_20Hz = Sonic_1_u_std_20Hz/Sonic_1_Umagmean_20Hz
Sonic_2_Iu_20Hz = Sonic_2_u_std_20Hz/Sonic_2_Umagmean_20Hz
Sonic_3_Iu_20Hz = Sonic_3_u_std_20Hz/Sonic_3_Umagmean_20Hz

Sonic_1_Iv_20Hz = Sonic_1_v_std_20Hz/Sonic_1_Umagmean_20Hz
Sonic_2_Iv_20Hz = Sonic_2_v_std_20Hz/Sonic_2_Umagmean_20Hz
Sonic_3_Iv_20Hz = Sonic_3_v_std_20Hz/Sonic_3_Umagmean_20Hz

Sonic_1_Iw_20Hz = Sonic_1_w_std_20Hz/Sonic_1_Umagmean_20Hz
Sonic_2_Iw_20Hz = Sonic_2_w_std_20Hz/Sonic_2_Umagmean_20Hz
Sonic_3_Iw_20Hz = Sonic_3_w_std_20Hz/Sonic_3_Umagmean_20Hz


# Plot signals
    
import os
import pandas as pd
import matplotlib.pyplot as plt

plt.figure()
plt.title("u time series (50Hz)")  
plt.plot(Sonic_1_u,label='Sonic_1')
plt.plot(Sonic_2_u,label='Sonic_2')
plt.plot(Sonic_3_u,label='Sonic_3')
plt.legend()

plt.figure()
plt.title("wind direction time series (50Hz)")  
plt.plot(Sonic_1_WD,label='Sonic_1')
plt.plot(Sonic_2_WD,label='Sonic_2')
plt.plot(Sonic_3_WD,label='Sonic_3')
plt.legend(fontsize=8)

plt.figure()
plt.title("u time series (20Hz)")  
plt.plot(Sonic_1_u_20Hz,label='Sonic_1')
plt.plot(Sonic_2_u_20Hz,label='Sonic_2')
plt.plot(Sonic_3_u_20Hz,label='Sonic_3')
plt.legend(fontsize=8)

plt.figure()
plt.title("v time series (20Hz)")  
plt.plot(Sonic_1_v_20Hz,label='Sonic_1')
plt.plot(Sonic_2_v_20Hz,label='Sonic_2')
plt.plot(Sonic_3_v_20Hz,label='Sonic_3')
plt.legend(fontsize=8)

plt.figure()
plt.title("w time series (20Hz)")  
plt.plot(Sonic_1_w_20Hz,label='Sonic_1')
plt.plot(Sonic_2_w_20Hz,label='Sonic_2')
plt.plot(Sonic_3_w_20Hz,label='Sonic_3')
plt.legend(fontsize=8)

plt.figure()
plt.title("wind direction time series (20Hz)")  
plt.plot(Sonic_1_WD_20Hz,label='Sonic_1')
plt.plot(Sonic_2_WD_20Hz,label='Sonic_2')
plt.plot(Sonic_3_WD_20Hz,label='Sonic_3')
plt.legend(fontsize=8)


import scipy

# Extract data by sonic in a series
U_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_u_20Hz)
U_corr_inflow_west_10042019_2325_2335_Sonic_2 = pd.Series(Sonic_2_u_20Hz)
U_corr_inflow_west_10042019_2325_2335_Sonic_3 = pd.Series(Sonic_3_u_20Hz)

V_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_v_20Hz)
V_corr_inflow_west_10042019_2325_2335_Sonic_2 = pd.Series(Sonic_2_v_20Hz)
V_corr_inflow_west_10042019_2325_2335_Sonic_3 = pd.Series(Sonic_3_v_20Hz)

W_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_w_20Hz)
W_corr_inflow_west_10042019_2325_2335_Sonic_2 = pd.Series(Sonic_2_w_20Hz)
W_corr_inflow_west_10042019_2325_2335_Sonic_3 = pd.Series(Sonic_3_w_20Hz)

T_corr_inflow_west_10042019_2325_2335_Sonic_1 = pd.Series(Sonic_1_Temperature_20Hz)

# Detrend
U_corr_inflow_west_10042019_2325_2335_Sonic_1[U_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
U_corr_inflow_west_10042019_2325_2335_Sonic_2[U_corr_inflow_west_10042019_2325_2335_Sonic_2.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) 
U_corr_inflow_west_10042019_2325_2335_Sonic_3[U_corr_inflow_west_10042019_2325_2335_Sonic_3.isna()==False] = scipy.signal.detrend(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) 

V_corr_inflow_west_10042019_2325_2335_Sonic_1[V_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_2[V_corr_inflow_west_10042019_2325_2335_Sonic_2.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) 
V_corr_inflow_west_10042019_2325_2335_Sonic_3[V_corr_inflow_west_10042019_2325_2335_Sonic_3.isna()==False] = scipy.signal.detrend(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) 

W_corr_inflow_west_10042019_2325_2335_Sonic_1[W_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_2[W_corr_inflow_west_10042019_2325_2335_Sonic_2.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) 
W_corr_inflow_west_10042019_2325_2335_Sonic_3[W_corr_inflow_west_10042019_2325_2335_Sonic_3.isna()==False] = scipy.signal.detrend(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) 

T_corr_inflow_west_10042019_2325_2335_Sonic_1[T_corr_inflow_west_10042019_2325_2335_Sonic_1.isna()==False] = scipy.signal.detrend(T_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) 

# Reynolds stresses and length scales (north)

inflow_uv_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*V_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_vw_Sonic_1_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_uw_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());
inflow_wT_Sonic_1_west_10042019_2325_2335 = (W_corr_inflow_west_10042019_2325_2335_Sonic_1*T_corr_inflow_west_10042019_2325_2335_Sonic_1).mean()-(W_corr_inflow_west_10042019_2325_2335_Sonic_1.mean()*T_corr_inflow_west_10042019_2325_2335_Sonic_1.mean());

inflow_uv_Sonic_2_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_2*V_corr_inflow_west_10042019_2325_2335_Sonic_2).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_2.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_2.mean());
inflow_vw_Sonic_2_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_2*W_corr_inflow_west_10042019_2325_2335_Sonic_2).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_2.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_2.mean());
inflow_uw_Sonic_2_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_2*W_corr_inflow_west_10042019_2325_2335_Sonic_2).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_2.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_2.mean());

inflow_uv_Sonic_3_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_3*V_corr_inflow_west_10042019_2325_2335_Sonic_3).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_3.mean()*V_corr_inflow_west_10042019_2325_2335_Sonic_3.mean());
inflow_vw_Sonic_3_west_10042019_2325_2335 = (V_corr_inflow_west_10042019_2325_2335_Sonic_3*W_corr_inflow_west_10042019_2325_2335_Sonic_3).mean()-(V_corr_inflow_west_10042019_2325_2335_Sonic_3.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_3.mean());
inflow_uw_Sonic_3_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_3*W_corr_inflow_west_10042019_2325_2335_Sonic_3).mean()-(U_corr_inflow_west_10042019_2325_2335_Sonic_3.mean()*W_corr_inflow_west_10042019_2325_2335_Sonic_3.mean());

utau_Sonic_1_west_10042019_2325_2335 = (inflow_uw_Sonic_1_west_10042019_2325_2335**2+inflow_vw_Sonic_1_west_10042019_2325_2335**2)**(1/4) 
utau_Sonic_2_west_10042019_2325_2335 = (inflow_uw_Sonic_2_west_10042019_2325_2335**2+inflow_vw_Sonic_2_west_10042019_2325_2335**2)**(1/4) 
utau_Sonic_3_west_10042019_2325_2335 = (inflow_uw_Sonic_3_west_10042019_2325_2335**2+inflow_vw_Sonic_3_west_10042019_2325_2335**2)**(1/4) 

L_Sonic_1_west_10042019_2325_2335 = -1*(utau_Sonic_1_west_10042019_2325_2335**3)/(0.4*(9.81/Sonic_1_Tmean_20Hz)*inflow_wT_Sonic_1_west_10042019_2325_2335)
zL_Sonic_1_west_10042019_2325_2335 = heights[0]/L_Sonic_1_west_10042019_2325_2335
inflow_uprimewprime_Sonic_1_west_10042019_2325_2335 = (U_corr_inflow_west_10042019_2325_2335_Sonic_1*W_corr_inflow_west_10042019_2325_2335_Sonic_1);



#%% PSD analysis


heights = [2.23,2.23,2.26] 
fs = 20

# Spectra
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch
from numpy import hanning
import math

overlap = 0
nblock = len(U_corr_inflow_west_10042019_2325_2335_Sonic_1)
win = np.hamming(math.floor(nblock/10))

f_U_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umean_20Hz)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_u_std_20Hz**2

f_U_corr_inflow_west_10042019_2325_2335_Sonic_2, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_2*heights[1]/abs(Sonic_2_Umean_20Hz)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_2*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2)/Sonic_2_u_std_20Hz**2
 
f_U_corr_inflow_west_10042019_2325_2335_Sonic_3, Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = welch(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = f_U_corr_inflow_west_10042019_2325_2335_Sonic_3*heights[2]/abs(Sonic_3_Umean_20Hz)
nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = (f_U_corr_inflow_west_10042019_2325_2335_Sonic_3*Pxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3)/Sonic_3_u_std_20Hz**2              
      
f_V_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umean_20Hz)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_v_std_20Hz**2

f_V_corr_inflow_west_10042019_2325_2335_Sonic_2, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_2*heights[1]/abs(Sonic_2_Umean_20Hz)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_2*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2)/Sonic_2_v_std_20Hz**2
 
f_V_corr_inflow_west_10042019_2325_2335_Sonic_3, Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = welch(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = f_V_corr_inflow_west_10042019_2325_2335_Sonic_3*heights[2]/abs(Sonic_3_Umean_20Hz)
nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = (f_V_corr_inflow_west_10042019_2325_2335_Sonic_3*Pxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3)/Sonic_3_v_std_20Hz**2              
      
f_W_corr_inflow_west_10042019_2325_2335_Sonic_1, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*heights[0]/abs(Sonic_1_Umean_20Hz)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_1*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)/Sonic_1_w_std_20Hz**2

f_W_corr_inflow_west_10042019_2325_2335_Sonic_2, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_2*heights[1]/abs(Sonic_2_Umean_20Hz)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_2*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2)/Sonic_2_w_std_20Hz**2
 
f_W_corr_inflow_west_10042019_2325_2335_Sonic_3, Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = welch(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), fs, window=win, noverlap=overlap, nfft=nblock, detrend='constant', return_onesided=True)
nf_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = f_W_corr_inflow_west_10042019_2325_2335_Sonic_3*heights[2]/abs(Sonic_3_Umean_20Hz)
nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = (f_W_corr_inflow_west_10042019_2325_2335_Sonic_3*Pxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3)/Sonic_3_w_std_20Hz**2              
      

# Smooth high frequency region
def runningMeanFast(x, N):
    """
    Calculates the running mean of an array x over a window size N.
    """
    return np.convolve(x, np.ones(N)/N, mode='same') 

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_2)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_2,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_2 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_2[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_2]

index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = list(np.where([abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_3)>0.3]))
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3[index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]:len(nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3)]
nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = runningMeanFast(nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_3,200)
nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_3 = [nPxxf_U_corr_inflow_west_10042019_2325_2335_Sonic_3[0:index_highfreq_U_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]-1],nPxxf_smooth_U_corr_inflow_west_10042019_2325_2335_Sonic_3]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_2)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_2,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_2 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_2[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_2]

index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = list(np.where([abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_3)>0.3]))
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3[index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]:len(nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3)]
nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = runningMeanFast(nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_3,200)
nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_3 = [nPxxf_V_corr_inflow_west_10042019_2325_2335_Sonic_3[0:index_highfreq_V_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]-1],nPxxf_smooth_V_corr_inflow_west_10042019_2325_2335_Sonic_3]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_1]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_2)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_2,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_2 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_2[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_2[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_2]

index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = list(np.where([abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_3)>0.3]))
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3[index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]:len(nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3)]
nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = runningMeanFast(nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_3,200)
nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_3 = [nPxxf_W_corr_inflow_west_10042019_2325_2335_Sonic_3[0:index_highfreq_W_corr_inflow_west_10042019_2325_2335_Sonic_3[0][0]-1],nPxxf_smooth_W_corr_inflow_west_10042019_2325_2335_Sonic_3]


plt.figure()
plt.subplot(1,2,1)
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_2[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_2[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_2[1], label='Sonic_2')            
plt.loglog(abs(nf_U_corr_inflow_west_10042019_2325_2335_Sonic_3[0:len(nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_3[1])]), nPxxf_mod_U_corr_inflow_west_10042019_2325_2335_Sonic_3[1], label='Sonic_3')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_u/\sigma_u$")
plt.title('inflow (north) streamwise u spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()
    
plt.subplot(1,2,1)
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_2[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_2[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_2[1], label='Sonic_2')            
plt.loglog(abs(nf_V_corr_inflow_west_10042019_2325_2335_Sonic_3[0:len(nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_3[1])]), nPxxf_mod_V_corr_inflow_west_10042019_2325_2335_Sonic_3[1], label='Sonic_3')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_v/\sigma_v$")
plt.title('inflow (north) spanwise v spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()

plt.subplot(1,2,1)
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_1[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_1[1], label='Sonic_1')            
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_2[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_2[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_2[1], label='Sonic_2')            
plt.loglog(abs(nf_W_corr_inflow_west_10042019_2325_2335_Sonic_3[0:len(nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_3[1])]), nPxxf_mod_W_corr_inflow_west_10042019_2325_2335_Sonic_3[1], label='Sonic_3')            
plt.legend(loc='lower left',fontsize=8)
plt.xlabel("$fz/U$")
plt.ylabel("$fS_w/\sigma_w$")
plt.title('inflow (north) vertical w spectra')
plt.xlim(10e-3, 10e-1)
plt.ylim(10e-3, 10e-1)
plt.show()



#%% LS exponential fit method

def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umean_20Hz)
Lux_west_10042019_2325_2335_Sonic_1 = Lux_west_10042019_2325_2335_Sonic_1[Lux_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_2 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_2_Umean_20Hz)
Lux_west_10042019_2325_2335_Sonic_2 = Lux_west_10042019_2325_2335_Sonic_2[Lux_west_10042019_2325_2335_Sonic_2>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) * np.dot(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))  # Normalize the result
lags = np.arange(-len(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) + 1, len(U_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lux_west_10042019_2325_2335_Sonic_3 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_3_Umean_20Hz)
Lux_west_10042019_2325_2335_Sonic_3 = Lux_west_10042019_2325_2335_Sonic_3[Lux_west_10042019_2325_2335_Sonic_3>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umean_20Hz)
Lvx_west_10042019_2325_2335_Sonic_1 = Lvx_west_10042019_2325_2335_Sonic_1[Lvx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_2 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_2_Umean_20Hz)
Lvx_west_10042019_2325_2335_Sonic_2 = Lvx_west_10042019_2325_2335_Sonic_2[Lvx_west_10042019_2325_2335_Sonic_2>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) * np.dot(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))  # Normalize the result
lags = np.arange(-len(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) + 1, len(V_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lvx_west_10042019_2325_2335_Sonic_3 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_3_Umean_20Hz)
Lvx_west_10042019_2325_2335_Sonic_3 = Lvx_west_10042019_2325_2335_Sonic_3[Lvx_west_10042019_2325_2335_Sonic_3>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_1.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_1 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_1_Umean_20Hz)
Lwx_west_10042019_2325_2335_Sonic_1 = Lwx_west_10042019_2325_2335_Sonic_1[Lwx_west_10042019_2325_2335_Sonic_1>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_2.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_2 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_2_Umean_20Hz)
Lwx_west_10042019_2325_2335_Sonic_2 = Lwx_west_10042019_2325_2335_Sonic_2[Lwx_west_10042019_2325_2335_Sonic_2>0]

autocorr_inflow_west_10042019_2325_2335 = np.correlate(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), mode='full') 
autocorr_inflow_west_10042019_2325_2335 /= np.sqrt(np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) * np.dot(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna(), W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))  # Normalize the result
lags = np.arange(-len(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()) + 1, len(W_corr_inflow_west_10042019_2325_2335_Sonic_3.dropna()))
Y = (lags, autocorr_inflow_west_10042019_2325_2335)
Lwx_west_10042019_2325_2335_Sonic_3 = Y[0][np.where(Y[1]==find_nearest(Y[1], value=1/np.e))]*(1/fs)*abs(Sonic_3_Umean_20Hz)
Lwx_west_10042019_2325_2335_Sonic_3 = Lwx_west_10042019_2325_2335_Sonic_3[Lwx_west_10042019_2325_2335_Sonic_3>0]







# Dataframe downsampling

#import pandas as pd

#dates = pd.to_datetime(['2025-03-25 08:00', '2025-03-25 08:10', '2025-03-25 08:20', '2025-03-25 08:30', '2025-03-25 08:40'])
#values = [10, 15, 20, 25, 30]
#df = pd.DataFrame({'value': values}, index=dates)

#downsampled_df = df.resample('20Min').mean()


