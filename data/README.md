# Data Folder

This folder contains the real ESP32 telemetry captured from the final CSV firmware.

## Files

- `esp32_sensor_log.csv` - real 150-row hardware validation run captured from COM3
- `sample_esp32_sensor_log.csv` - small sample dataset for testing the analysis script before hardware logging

## Real Run Summary

- Rows analyzed: 150
- Temperature range: 29.00 C to 30.90 C
- Humidity range: 40.00% to 41.00%
- Light ADC range: 2432 to 2966
- Motion values observed: 0 and 1
- Status counts: `{'WARN': 150}`

`WARN` is expected because the firmware warning threshold is set to 29.0 C.
