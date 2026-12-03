# SMART SOIL — Soil Moisture & pH Advisory System

SMART SOIL is an ESP32-based soil-monitoring prototype. It is being developed to collect soil-moisture, temperature and pH readings and pass them to the Farmer Buddy app for farmer-facing guidance.

The prototype is still under development. PCB design exports are not proof that the board has been manufactured or electrically validated.

## Project overview

- Controller: ESP32 development board (exact 30-pin USB Type-C compatible model is still to be confirmed).
- Sensors: capacitive soil-moisture sensor, DS18B20 temperature probe and pH electrode/interface module.
- Local interface: 0.96-inch SSD1306 OLED, status LEDs and buzzer.
- Phone connection: Bluetooth Low Energy (BLE), subject to end-to-end testing.
- App: Farmer Buddy prototype.

## Hardware and sourcing documents

- [Hardware overview](hardware/README.md)
- [Editable EasyEDA backup and PCB exports](hardware/)
- [Schematic files and checks](hardware/schematic/README.md)
- [PCB files and enclosure preparation](hardware/pcb/README.md)
- [Prototype procurement BOM — Quartz Components + pH buffers](hardware/BOM_Procurement_Quartz_2026-12-03.csv)
- [Procurement notes, pricing assumptions and blockers](hardware/BOM_README.md)

## Funding BOM

The root [bom.csv](bom.csv) is kept separate for the Fallen funding scope and currently lists custom PCB fabrication only. It excludes ready-made ESP32 development boards, pH interface modules and other off-the-shelf modules. Do not use the prototype procurement BOM as the Fallen funding-cost total; it includes retail modules and calibration materials that are not custom PCB fabrication.

The funding amount and PCB manufacturing quote must be reconciled against the final board size, manufacturer, shipping and any applicable taxes before resubmission.

## Important unresolved checks

1. Confirm an ESP32-WROOM-32 30-pin USB Type-C development board that physically matches the PCB footprint. The Quartz 30-pin WROOM listing found during sourcing is Micro-USB, not Type-C.
2. Reconcile the pH module footprint and protect the ESP32 ADC input from the module's possible 0–5V analog output.
3. Replace or verify the DS18B20 footprint/connector because the selected waterproof probe is a cabled assembly, not a bare TO-92 component.
4. Confirm the buzzer footprint against the selected two-wire buzzer.
5. Review battery charging, protection and regulated power delivery before battery operation.
6. Run and save ERC/DRC reports and physically check all component dimensions before fabrication.
7. Design and verify the enclosure only after the actual modules and connector locations are confirmed.

## Work log

Record actual session duration, specific work completed, outcomes and contemporaneous evidence. Do not add reconstructed or estimated time to tracked-hour totals.
