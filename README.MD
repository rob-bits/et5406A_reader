# Installation guide
- do not use usb male to female extender cable. It can cause usb drop
- use the CH341SER.EXE to update the drive if connection error persist
- use the et5406a_measure.py script

# et5406a_measure.py
- it periodically measures all values (voltage, current, power, resistance) with period of 5 sec
- in every ~2min it toggles the load
- saved the measurements with timestamp to csv file