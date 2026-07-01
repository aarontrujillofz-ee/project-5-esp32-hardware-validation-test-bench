# File Manifest

## Firmware

Each Arduino sketch is inside a same-name sketch folder so Arduino IDE can open it cleanly.

- `firmware/00_esp32_heartbeat_test/esp32_heartbeat_test/esp32_heartbeat_test.ino` - bare ESP32 heartbeat test
- `firmware/01_dht11_only_test/dht11_only_test/dht11_only_test.ino` - DHT11 only bring-up
- `firmware/02_ldr_only_test/ldr_only_test/ldr_only_test.ino` - LDR voltage-divider ADC test
- `firmware/03_pir_only_test/pir_only_test/pir_only_test.ino` - PIR digital motion test
- `firmware/04_dht11_ldr_combined_test/dht11_ldr_combined_test/dht11_ldr_combined_test.ino` - DHT11 + LDR combined test
- `firmware/05_dht11_ldr_pir_combined_test/dht11_ldr_pir_combined_test/dht11_ldr_pir_combined_test.ino` - three-sensor combined test
- `firmware/06_final_csv_firmware/esp32_validation_test_bench_csv/esp32_validation_test_bench_csv.ino` - canonical final CSV firmware

## Python

- `scripts/serial_logger.py` - logs ESP32 CSV telemetry from COM3 and filters boot junk
- `scripts/analyze_log.py` - analyzes CSV data and generates plots, text summary, and PDF report

## Data

- `data/esp32_sensor_log.csv` - real 150-row hardware validation run
- `data/sample_esp32_sensor_log.csv` - sample CSV for testing without hardware
- `data/README.md` - notes for the data folder

## Reports

- `reports/project5_validation_report.pdf` - generated validation report from real data
- `reports/project5_validation_summary.txt` - generated text summary from real data
- `reports/temperature_validation_plot.png` - generated temperature plot from real data
- `reports/light_adc_validation_plot.png` - generated LDR ADC plot from real data
- `reports/project5_sample_validation_summary.txt` - sample analysis summary
- `reports/temperature_validation_plot_sample.png` - sample temperature plot
- `reports/light_adc_validation_plot_sample.png` - sample LDR plot

## Evidence

- `evidence_logs/00_esp32_heartbeat_pass.txt` - heartbeat evidence
- `evidence_logs/01_dht11_only_pass.txt` - DHT11 evidence
- `evidence_logs/02_ldr_only_pass.txt` - LDR evidence
- `evidence_logs/03_dht11_ldr_combined_pass.txt` - DHT11 + LDR evidence
- `evidence_logs/04_pir_only_pass.txt` - PIR evidence
- `evidence_logs/05_dht11_ldr_pir_combined_pass.txt` - three-sensor evidence
- `evidence_logs/06_final_csv_firmware_pass.txt` - CSV firmware evidence
- `evidence_logs/07_python_logger_analysis_pass.txt` - final Python logger and analysis evidence
- `photos/` - build photos and screenshot evidence

## Documentation

- `README.md` - project overview, final result, setup/run instructions
- `WIRING.md` - pin map, DHT11/LDR/PIR wiring diagrams, PIR warm-up note
- `docs/DHT11_10k_Pullup_ESP32_P4_Wiring_Reference.pdf` - DHT11 pull-up wiring detail
- `docs/ESP32_LDR_Photoresistor_P34_Specs_Circuit_Guide.pdf` - LDR voltage divider specs
- `docs/Aaron_Trujillo_Project5_ESP32_P_Label_Corrected_Guide.pdf` - corrected pin-label reference
- `docs/Aaron_Trujillo_Project5_Status_Report_ESP32_DHT11_LDR_Next.pdf` - status report / next-steps writeup
- `docs/esp-32D-layout.jpg` - ESP32-D board pinout diagram
- `docs/CLEANUP_REPORT.md` - record of repo cleanup changes
- `docs/FILE_MANIFEST.md` - this file
