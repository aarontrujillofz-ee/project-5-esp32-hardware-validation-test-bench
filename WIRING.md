# Project 5 Wiring Reference

## ESP32 Pins Used

| Function | Board Label | GPIO Number |
|---|---:|---:|
| DHT11 DATA | P4 | GPIO4 |
| LDR ADC node | P34 | GPIO34 |
| PIR OUT | P27 | GPIO27 |
| Power | 3V3 | 3.3 V |
| Ground | GND | GND |

## DHT11 Bare Sensor

Front grille facing you:

```text
Pin 1   Pin 2   Pin 3   Pin 4
VCC     DATA    NC      GND
```

Connections:

```text
Pin 1 VCC   -> 3V3
Pin 2 DATA  -> P4 / GPIO4
Pin 3 NC    -> nothing
Pin 4 GND   -> GND
10kΩ resistor between Pin 1 and Pin 2
```

## LDR Voltage Divider

```text
3V3 -> LDR -> ADC node -> 10kΩ -> GND
               |
               +-> P34 / GPIO34
```

## PIR

```text
PIR VCC -> 3V3
PIR OUT -> P27 / GPIO27
PIR GND -> GND
```

## Safety

- Use 3V3 logic for ESP32 GPIO.
- Do not feed 5V into ESP32 inputs.
- Avoid P0, P2, P12, and P15 for general sensor wiring because they can affect boot behavior.
- If uploads fail with sensors attached, upload firmware with bare ESP32, then reconnect sensors after upload.


## PIR Warm-Up Note

PIR modules commonly need about **30-60 seconds** after power-up to stabilize. During that warm-up window, the output may false-trigger or look inconsistent. For validation evidence, wait for the sensor to settle before recording pass/fail behavior.

