# Cleanup Report

This ZIP was cleaned after review feedback.

## Removed

- Loose duplicate root files from the ZIP package.
- Duplicate project-root PDFs that were already stored in `docs/`.
- Duplicate project-root image that was already stored in `photos/`.
- Old `LDR-only-test-code/` folder.
- Old `PIR-only-test-code/` folder.
- Duplicate loose final firmware file at `firmware/esp32_validation_test_bench_csv.ino`.

## Improved

- Arduino sketches are now stored inside same-name sketch folders.
- `serial_logger.py` includes a clear COM-port portability comment.
- `WIRING.md` includes a PIR warm-up/false-trigger note.
- `README.md` now points to the canonical final CSV firmware path.

## Canonical Final Firmware

```text
firmware/06_final_csv_firmware/esp32_validation_test_bench_csv/esp32_validation_test_bench_csv.ino
```

## Final GitHub-Ready Update

- Added real `data/esp32_sensor_log.csv` from the 150-row ESP32 run.
- Regenerated real-data plots in `reports/`.
- Regenerated `reports/project5_validation_summary.txt`.
- Regenerated `reports/project5_validation_report.pdf`.
- Updated `README.md`, `data/README.md`, and `docs/FILE_MANIFEST.md` to show completed status.
