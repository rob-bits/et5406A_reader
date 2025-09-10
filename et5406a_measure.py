# According to the ET54 series SCPI protocol documentation, the correct commands for measuring voltage, current, and power are:

# For Individual Measurements:
# Voltage measurement: MEAS:VOLTage?

# Current measurement: MEAS:CURRent?

# Power measurement: MEAS:POWer?

# For All Measurements at Once:
# All measurements: MEAS:ALL?

# This single command returns current, voltage, power, and resistance values separated by commas.

#!/usr/bin/env python3
"""
ET5406A+ Electronic Load Data Logger
Logs measurements from ET5406A+ programmable DC electronic load to CSV file

Author: Generated script for ET5406A+ logging
Requirements: pyserial (pip install pyserial)
Usage: python electronic_load_logger.py
"""

import serial
import csv
import time
from datetime import datetime
import sys
import os

def log_electronic_load_data():
    """
    Log data from ET5406A+ electronic load to CSV file
    """

    # Configuration
    COM_PORT = 'COM11'
    BAUD_RATE = 9600
    MEASUREMENT_INTERVAL = 5  # seconds between measurements
    CSV_FILENAME = f'electronic_load_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'

    # CSV headers
    CSV_HEADERS = ['Timestamp', 'Current_A', 'Voltage_V', 'Power_W', 'Resistance_Ohm']

    try:
        # Open serial port
        print(f"Opening serial port {COM_PORT} at {BAUD_RATE} baud...")
        ser = serial.Serial(
            port=COM_PORT,
            baudrate=BAUD_RATE,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=2.0,
            xonxoff=False,
            rtscts=False,
            dsrdtr=False
        )

        # Clear any existing data in buffer
        #ser.flushInput()
        #ser.flushOutput()

        print(f"Serial port {COM_PORT} opened successfully")
        print(f"Logging data to {CSV_FILENAME} every {MEASUREMENT_INTERVAL} seconds")
        print("Press Ctrl+C to stop logging")
        print("-" * 70)
        print("Count | Timestamp           | Current(A) | Voltage(V) | Power(W) | Resistance(Ω) | outputState")
        print("-" * 70)

        # Create CSV file and write headers
        with open(CSV_FILENAME, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(CSV_HEADERS)

            measurement_count = 0
            outputState = 0
            stateCnt = 0
            commandMeasure = "MEAS:ALL?\n\r"
            commandTurnOn = "CH:SW ON\n\r"
            commandTurnOff = "CH:SW OFF\n\r"

            while True:
                try:
                    # Send measurement command
                    ser.write(commandMeasure.encode('utf-8'))

                    # Wait a bit for response
                    time.sleep(0.2)

                    # Read response
                    response = ser.readline().decode('utf-8').strip()

                    if response:
                        # Parse the response
                        # Expected format: "R 0.011  20.361  0.23  1821.052"
                        parts = response.split()

                        if len(parts) >= 5 and parts[0] == 'R':
                            try:
                                current = float(parts[1])     # Amperes
                                voltage = float(parts[2])     # Volts
                                power = float(parts[3])       # Watts
                                resistance = float(parts[4])  # Ohms

                                # Get current timestamp
                                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                                # Write to CSV
                                writer.writerow([timestamp, current, voltage, power, resistance, outputState])
                                csvfile.flush()  # Ensure data is written immediately

                                measurement_count += 1
                                stateCnt += 1

                                if stateCnt >= 24:
                                    stateCnt = 0
                                    outputState ^= 1
                                    if outputState:
                                        ser.write(commandTurnOn.encode('utf-8'))
                                    else:
                                        ser.write(commandTurnOff.encode('utf-8'))
                                    # Wait a bit for response
                                    time.sleep(0.2)

                                    # Read response
                                    response = ser.readline().decode('utf-8').strip()


                                # Print to console with formatted output
                                print(f"{measurement_count:5d} | {timestamp} | {current:10.3f} | {voltage:10.3f} | {power:8.3f} | {resistance:12.3f} | {outputState}")

                            except ValueError as ve:
                                print(f"Warning: Could not parse numeric values: {ve}")
                                print(f"Raw response: {response}")

                        else:
                            print(f"Warning: Unexpected response format: {response}")
                            print(f"Expected: 'R <current> <voltage> <power> <resistance> <outputState>'")

                    else:
                        print("Warning: No response received from device")

                    # Wait for next measurement
                    time.sleep(MEASUREMENT_INTERVAL)

                except KeyboardInterrupt:
                    print("\n" + "="*70)
                    print("Logging stopped by user (Ctrl+C)")
                    print(f"Total measurements recorded: {measurement_count}")
                    break

                except serial.SerialTimeoutException:
                    print("Timeout: Device did not respond within expected time")

                except Exception as e:
                    print(f"Error during measurement: {e}")
                    print("Retrying in 1 second...")
                    time.sleep(1)

    except serial.SerialException as e:
        print(f"Serial port error: {e}")
        print("\nTroubleshooting:")
        print(f"- Ensure device is connected to {COM_PORT}")
        print("- Check that port is not being used by another application")
        print("- Verify device is powered on and responding")
        print("- Try different baud rates if connection issues persist")
        return False

    except FileNotFoundError:
        print("Error: Could not create CSV file. Check write permissions.")
        return False

    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

    finally:
        try:
            if 'ser' in locals() and ser.is_open:
                ser.close()
                print(f"\nSerial port {COM_PORT} closed")

            if 'CSV_FILENAME' in locals():
                if os.path.exists(CSV_FILENAME):
                    file_size = os.path.getsize(CSV_FILENAME)
                    print(f"Data saved to {CSV_FILENAME} ({file_size} bytes)")
                else:
                    print("Warning: CSV file was not created")
        except Exception as cleanup_error:
            print(f"Cleanup error: {cleanup_error}")

    return True

def main():
    """
    Main function with error handling
    """
    print("ET5406A+ Electronic Load Data Logger")
    print("="*40)

    # Check if pyserial is installed
    try:
        import serial
    except ImportError:
        print("Error: pyserial module not found")
        print("Install it using: pip install pyserial")
        print("or: python -m pip install pyserial")
        return

    # Check Python version
    if sys.version_info < (3, 6):
        print("Warning: Python 3.6+ recommended for best compatibility")

    print("Starting data logging...")
    success = log_electronic_load_data()

    if success:
        print("\nLogging completed successfully")
    else:
        print("\nLogging failed - check error messages above")

if __name__ == "__main__":
    main()