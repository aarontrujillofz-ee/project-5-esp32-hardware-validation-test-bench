# Project 5: ESP32 Hardware Validation Test Bench

**Owner:** Aaron Trujillo  
**Board:** ESP-32D / ESP32 Dev Module  
**Status:** Complete - hardware bring-up, CSV logging, Python analysis, plots, and PDF report all generated.

This project is an ESP32-based hardware validation test bench. It demonstrates a complete engineering evidence chain:

```text
requirements -> circuit -> firmware -> clean telemetry -> Python logging -> plots -> PDF report -> GitHub portfolio evidence
```

## Final Result

A real ESP32 telemetry run was logged and analyzed successfully.

| Result Item | Outcome |
|---|---|
| Real CSV data file | `data/esp32_sensor_log.csv` |
| Rows analyzed | 150 |
| Temperature range | 29.00 C to 30.90 C |
| Humidity range | 40.00% to 41.00% |
| Light ADC range | 2432 to 2966 |
| Motion states observed | 0 and 1 |
| Status counts | `{'WARN': 150}` |
| Data-quality checks | PASS |
| Plots generated | PASS |
| PDF report generated | PASS |

`WARN` is expected for this run because the firmware warning threshold is intentionally set to 29.0 C and the measured temperature stayed around 29-31 C.

## Current Hardware Status

| Step | Subsystem | ESP32 Pin | Status |
|---|---|---:|---|
| 1 | ESP32 heartbeat / COM3 / driver | USB | PASS |
| 2 | DHT11 temperature/humidity | P4 / GPIO4 | PASS |
| 3 | DHT11 10k pull-up/data-line test | P4 / GPIO4 | PASS |
| 4 | LDR photoresistor voltage divider | P34 / GPIO34 | PASS |
| 5 | DHT11 + LDR combined | P4 + P34 | PASS |
| 6 | PIR motion sensor | P27 / GPIO27 | PASS |
| 7 | DHT11 + LDR + PIR combined | P4 + P34 + P27 | PASS |
| 8 | Final CSV firmware | P4 + P34 + P27 | PASS |
| 9 | Python serial logger | COM3 | PASS |
| 10 | Python analysis plot/report | CSV | PASS |

## Final Wiring

### DHT11 bare 4-pin sensor

Front grille facing you, legs downward:

| DHT11 Pin | Function | ESP32 Connection |
|---|---|---|
| Pin 1 | VCC | 3V3 |
| Pin 2 | DATA | P4 / GPIO4 |
| Pin 3 | NC | Nothing |
| Pin 4 | GND | GND |

Add a **10k ohm pull-up resistor between Pin 1 VCC and Pin 2 DATA**.

### LDR / photoresistor voltage divider

```text
3V3 -> LDR -> ADC node -> 10k ohm resistor -> GND
               |
               +-> P34 / GPIO34
```

### PIR motion sensor

| PIR Pin | ESP32 Connection |
|---|---|
| VCC | 3V3 |
| OUT / DOUT | P27 / GPIO27 |
| GND | GND |

PIR modules commonly need 30-60 seconds after power-up to stabilize.

## Arduino Setup

| Setting | Value |
|---|---|
| Board | ESP32 Dev Module |
| Port | COM3 |
| Upload Speed | 115200 if uploads are unstable |
| Serial Monitor baud | 115200 |

If upload hangs at `Connecting...`, hold **IO0 / BOOT** until writing begins, then release.

## Final Firmware

Use:

```text
firmware/06_final_csv_firmware/esp32_validation_test_bench_csv/esp32_validation_test_bench_csv.ino
```

Expected Serial Monitor output:

```csv
time_ms,temp_c,humidity_pct,light_adc,motion,status
3059,30.50,41.00,2928,0,WARN
5084,30.20,41.00,2931,0,WARN
7109,30.00,41.00,2946,1,WARN
```

## Python Logging

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the logger from the project root:

```powershell
python scripts\serial_logger.py
```

The logger saves:

```text
data/esp32_sensor_log.csv
```

The logger filters out ESP32 boot junk such as `ets Jul 29 2019` and `rst:0x1`.

## Python Analysis

After logging data, run:

```powershell
python scripts\analyze_log.py
```

Outputs:

```text
reports/temperature_validation_plot.png
reports/light_adc_validation_plot.png
reports/project5_validation_summary.txt
reports/project5_validation_report.pdf
```

## Repository Structure

```text
firmware/        Arduino sketches for bring-up and final CSV firmware
scripts/         Python serial logging and analysis scripts
data/            Real and sample ESP32 CSV data
reports/         Generated plots, text summary, and PDF validation report
photos/          Build photos and evidence images
evidence_logs/   Text evidence from each validation stage
docs/            Wiring PDFs, board reference, cleanup report, file manifest
```

## Portfolio Summary

Built and validated an ESP32 hardware test bench using a DHT11 temperature/humidity sensor, LDR photoresistor voltage divider, and PIR motion sensor. Implemented staged firmware bring-up, clean CSV telemetry, Python serial logging, automated data-quality checks, validation plots, and a generated PDF report. The final 150-sample run passed all data-quality checks and produced GitHub-ready engineering evidence.
