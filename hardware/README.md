# Hardware

This folder contains the SMART SOIL circuit, PCB and component-purchasing documentation.

## Prototype parts

- ESP32-WROOM-32 30-pin development board (USB Type-C variant required; exact compatible stock item not yet confirmed)
- Capacitive soil-moisture sensor
- Waterproof DS18B20 temperature probe
- pH interface module and BNC pH electrode
- pH 4.00 / 7.00 / 9.20 calibration buffers
- 0.96-inch SSD1306 I2C OLED
- Status LEDs and buzzer
- 18650 cell holder and a separately verified charging/protection/power path

## BOM files

- [Prototype procurement BOM](BOM_Procurement_Quartz_2026-12-03.csv): retail component sourcing, supplier SKUs, listed prices and compatibility notes.
- [Procurement notes](BOM_README.md): price basis, separate pH buffer supplier and purchase blockers.
- [Fallen funding BOM](../bom.csv): custom PCB fabrication funding scope only. It is not the retail procurement list.

The superseded 2 December BOM was removed because its component designators/footprints did not match the newer PCB export.

## Current design status

- [Schematic files and checks](schematic/README.md) have been exported from EasyEDA.
- [PCB files and enclosure preparation](pcb/README.md) contain the latest design exports.
- The PCB is a design-stage prototype and has not yet been electrically validated or manufactured.
- Exact ESP32 Type-C board, pH module connection, buzzer, DS18B20 cable termination and battery holder must be checked against the real purchased parts.

## Important checks before ordering or powering

1. Confirm that the ESP32 board's pinout, header spacing, board outline and USB-C connector position match the PCB.
2. Confirm all analog sensor signals are within ESP32 ADC input limits. The sourced pH module listing specifies an analog output range of 0–5V; protect/scale this before connecting to an ESP32 ADC.
3. GPIO34 and GPIO35 are input-only on the classic ESP32; do not assign them to LEDs or a buzzer.
4. Give the DS18B20 data line the required pull-up resistor to 3.3V and use the correct cable connector.
5. Check that no two functions share the same GPIO by mistake.
6. Do not connect an 18650 cell or solar panel directly to the ESP32. Confirm cell protection, charging and a suitable regulated supply.
7. Run EasyEDA ERC and PCB DRC, inspect the 3D view and physically verify connector positions.

This is a design-stage project. Update this folder after the assembled prototype has been tested.
