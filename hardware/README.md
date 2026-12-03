# Hardware

This folder contains the SMART SOIL circuit, PCB and component documentation.

## Current design snapshot

The latest PCB and schematic exports in this repository are dated **3 December 2026**. The EasyEDA backup archive is at [BackupProjects_astha5517o_personal_1_20261203.zip](BackupProjects_astha5517o_personal_1_20261203.zip).

The current PCB fabrication dialog screenshot reported an envelope of **121.67 × 70.82 mm**, 2 copper layers and a quantity of 5. Confirm the dimensions again in EasyEDA before ordering; the SVG export page dimensions are not a substitute for the board-outline measurement.

The pick-and-place export lists these placed designators: BT1, J4, LED1, LED2, LS1, MCU1, R1–R4, U1–U4. See [the CSV](pcb/PickAndPlace_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.csv).

## Hardware files

- [PCB design notes and export inventory](pcb/README.md)
- [PCB PDF/PNG/SVG, OBJ archive and pick-and-place CSV](pcb/)
- [Schematic notes and 3 December exports](schematic/README.md)
- [Hardware BOM export](BOM_Smart-soil-and-ai-ph-advisory-system_2026-12-02.csv)

## Important review findings — resolve before ordering

1. **BOM versus pick-and-place mismatch:** the 2 December BOM and 3 December pick-and-place CSV do not describe the same designators/footprints consistently. For example, the BOM describes J2 as a PH_SIGNAL using a DS18B20-named footprint, while the pick-and-place export lists U2 as a PH_4502C pH-sensor footprint. Regenerate the BOM from the same current EasyEDA project as the PCB and reconcile every designator.
2. **Battery mounting:** BT1 is assigned an 18650-sized footprint. Confirm whether this is an actual battery holder/connector footprint and not merely a cell outline. The enclosure must support the real holder and prevent the cell from being loose.
3. **ESP32 fit:** MCU1 uses an ESP32-WROOM-32-30PIN footprint. Confirm the exact development-board variant, header pitch, board outline, USB-C position and component height against the physical ESP32.
4. **pH section:** verify that the actual pH interface board and probe are represented correctly. Check its output voltage under its intended supply and ensure the ESP32 ADC input is protected.
5. **Moisture probe:** confirm whether U3 is the sensor PCB itself or a connector/footprint for an external HW-390 probe. The enclosure must not obstruct the sensing surface or put the electronics in direct soil contact.
6. **Temperature sensor:** confirm the actual DS18B20 package/connector and cable exit. A waterproof probe is normally mounted externally and connected by cable.
7. **Power:** verify the complete battery, charging, protection and regulator design. The hardware BOM lists a 3.7 V battery and an XC6206 3.3 V regulator, but the full charging/protection arrangement must be confirmed before battery operation.
8. **DRC/ERC:** a zero-error indicator in the editor is useful, but save dated ERC/DRC reports and still perform manual electrical review. A clean DRC does not prove that the pin mapping or voltage design is correct.

## Design status

This is a design-stage prototype. Do not claim that the PCB is electrically validated, manufactured, waterproof or field-ready until those checks and physical tests have been completed.
