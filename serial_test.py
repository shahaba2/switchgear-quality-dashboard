import serial
import time

port = input("Enter Arduino COM port: ")

with serial.Serial(port, 9600, timeout=1) as arduino:

    time.sleep(2)
    arduino.reset_input_buffer()

    print("Arduino connected. Waiting for inspection results...")

    try:
        while True:
            result = arduino.readline().decode().strip()

            if result in ["PASS", "FAIL"]:
                print(f"Inspection result received: {result}")

    except KeyboardInterrupt:
        print("Connection closed.")
