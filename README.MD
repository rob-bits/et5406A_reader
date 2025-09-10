# Installation guide
- do not use usb male to female extender cable. It can cause usb drop
- use the CH341SER.EXE to update the drive if connection error persist
- use the et5406a_measure.py script

# et5406a_measure.py
- it periodically measures all values (voltage, current, power, resistance) with period of 5 sec
- in every ~2min it toggles the load
- saved the measurements with timestamp to csv file

# Additional info

According to the ET54 series SCPI protocol documentation, the correct commands for measuring voltage, current, and power are:

For Individual Measurements:
Voltage measurement: MEAS:VOLTage?

Current measurement: MEAS:CURRent?

Power measurement: MEAS:POWer?

For All Measurements at Once:
All measurements: MEAS:ALL?

The commands must be terminated with \n\r

This single command returns current, voltage, power, and resistance values separated by commas.

Example output:
MEAS:ALL?
R 0.000  20.363   0.00   0.000
MEAS:ALL?
R 0.011  20.361  0.23  1821.052
