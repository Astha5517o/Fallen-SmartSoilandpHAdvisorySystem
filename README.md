# SMART SOIL — Soil Moisture & pH Advisory System

SMART SOIL is an ESP32-based soil-monitoring prototype intended to collect soil-moisture, temperature and pH-interface readings and pass them to the Farmer Buddy app for farmer-facing guidance.

The project is still under development. PCB files in this repository are design exports, not proof that the board has been manufactured or electrically validated.

## Project overview

- **Controller:** ESP32 development board (the exact 30-pin board/footprint must be checked against the physical unit).
- **Sensors:** capacitive soil-moisture sensor, DS18B20 temperature probe and an external pH probe/interface.
- **Local interface:** 0.96-inch SSD1306 OLED, status LEDs and buzzer.
- **Phone connection:** Bluetooth Low Energy (BLE), subject to firmware and end-to-end testing.
- **App:** [Farmer Buddy preview](https://farmerbuddy.ai.studio).

## Hardware design files

See [hardware/README.md](hardware/README.md) for the current hardware status and [hardware/pcb/README.md](hardware/pcb/README.md) for the PCB export inventory, dimensions and mechanical-design notes.

### PCB exports (3 December 2026)

- EasyEDA backup archive: [hardware/BackupProjects_astha5517o_personal_1_20261203.zip](hardware/BackupProjects_astha5517o_personal_1_20261203.zip)
- PCB 3D OBJ export archive: [hardware/pcb/OBJ_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.zip](hardware/pcb/OBJ_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.zip)
- PCB PDF, PNG and SVG: [hardware/pcb/](hardware/pcb/)
- Pick-and-place export: [hardware/pcb/PickAndPlace_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.csv](hardware/pcb/PickAndPlace_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.csv)

### Schematic exports (3 December 2026)

- [Schematic PDF](hardware/schematic/Schematic_Smart-soil-and-ai-ph-advisory-system_2026-12-03.pdf)
- [Schematic SVG](hardware/schematic/Schematic_Smart-soil-and-ai-ph-advisory-system_2026-12-03.svg)
- [Schematic notes](hardware/schematic/README.md)

**Manufacturing file status:** A current Gerber ZIP is not present in the repository tree at this revision. Export a fresh Gerber ZIP from the same EasyEDA PCB revision after the final electrical and mechanical checks. Do not use the OBJ ZIP as a manufacturing file.

## Bill of materials

- [Hardware BOM export (2 December 2026)](hardware/BOM_Smart-soil-and-ai-ph-advisory-system_2026-12-02.csv)
- [Funding BOM](bom.csv)

The hardware BOM is an exported design/component list. It is not yet reconciled with the 3 December pick-and-place file. The funding BOM currently contains a single $60.38 line, while older README text had conflicting totals. Treat the funding total as **pending reconciliation** until each requested item, quantity, supplier quote, shipping and tax is checked against the current funding scope.

## Firmware and app status

The [firmware folder](firmware/README.md) currently documents planned functions; it explicitly states that a complete tested firmware release is not yet included. Do not describe BLE/app integration as complete until the latest hardware and firmware have been tested together.

## Mechanical enclosure

The enclosure has not yet been designed or verified. The next stage is to import the current PCB assembly into a parametric CAD tool, check the real component heights and connector access, then design and export individual enclosure parts and a complete assembly. See [PCB and enclosure notes](hardware/pcb/README.md).

## Validation still required before fabrication

1. Confirm the exact ESP32 development-board model and its physical dimensions, header pitch and USB-C location.
2. Reconcile the 2 December BOM with the 3 December pick-and-place export and schematic.
3. Verify the footprints for the battery holder/connection, pH interface, moisture sensor and temperature probe against the actual purchased parts.
4. Review the pH-interface output voltage and protect the ESP32 ADC input as required by the actual module.
5. Verify battery charging, cell protection and regulated supply architecture. Do not connect a cell or solar panel directly to the ESP32.
6. Run and save ERC and DRC reports; inspect the Gerber preview and drill files.
7. Check the enclosure clearance, display window, USB-C access, probe cable exits, mounting and splash protection.
8. Test the assembled prototype and record measured results.

## Work log and evidence

Use [progress/work-log-template.md](progress/work-log-template.md) for future sessions. Record actual work, duration and contemporaneous evidence. Reconstructed notes must remain labelled as reconstructed and must not be added to tracked-hour totals.
