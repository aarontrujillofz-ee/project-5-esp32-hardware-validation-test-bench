import csv
import time
from pathlib import Path

import serial
from serial import SerialException

# Change PORT if your ESP32 appears on a different COM port.
# Windows example: "COM3"
# Linux example: "/dev/ttyUSB0"
# macOS example: "/dev/cu.usbserial-0001"
PORT = "COM3"
BAUD = 115200
OUT = Path("data/esp32_sensor_log.csv")

HEADER = ["time_ms", "temp_c", "humidity_pct", "light_adc", "motion", "status"]
HEADER_LINE = ",".join(HEADER)

OUT.parent.mkdir(exist_ok=True)

def is_valid_data_line(line: str) -> bool:
    parts = line.split(",")

    if len(parts) != 6:
        return False

    if line == HEADER_LINE:
        return True

    try:
        int(parts[0])      # time_ms
        float(parts[1])    # temp_c
        float(parts[2])    # humidity_pct
        int(parts[3])      # light_adc
        int(parts[4])      # motion
        status = parts[5]
    except ValueError:
        return False

    return status in {"PASS", "WARN", "FAIL"}

def main():
    print(f"Logging ESP32 data from {PORT} at {BAUD} baud.")
    print(f"Saving to {OUT}")
    print("Press Ctrl+C to stop.")

    wrote_header = OUT.exists() and OUT.stat().st_size > 0

    try:
        with serial.Serial(PORT, BAUD, timeout=2) as ser, OUT.open("a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            # ESP32 often resets when the serial port opens.
            time.sleep(2)

            while True:
                raw = ser.readline().decode(errors="ignore").strip()

                if not raw:
                    continue

                print(raw)

                # Filters out ESP32 boot text such as "ets Jul 29 2019" and "rst:0x1".
                if not is_valid_data_line(raw):
                    continue

                # Avoid duplicate header rows after ESP32 reset/reconnect.
                if raw == HEADER_LINE:
                    if not wrote_header:
                        writer.writerow(HEADER)
                        f.flush()
                        wrote_header = True
                    continue

                if not wrote_header:
                    writer.writerow(HEADER)
                    wrote_header = True

                writer.writerow(raw.split(","))
                f.flush()

    except KeyboardInterrupt:
        print("\nLogging stopped by user.")

    except SerialException as e:
        print(f"\nSerial error: {e}")
        print("Check COM port, USB cable, and whether Arduino Serial Monitor is already open.")

if __name__ == "__main__":
    main()
