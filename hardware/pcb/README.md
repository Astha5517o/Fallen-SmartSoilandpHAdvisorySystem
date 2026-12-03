# PCB design and enclosure preparation

## Latest design files — 3 December 2026

- [EasyEDA project backup ZIP](../BackupProjects_astha5517o_personal_1_20261203.zip)
- [PCB 3D OBJ export ZIP](OBJ_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.zip)
- [PCB PDF](PCB_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.pdf)
- [PCB PNG](PCB_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.png)
- [PCB SVG (fabrication/documentation view)](PCB_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.svg)
- [PCB SVG (design view)](PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.svg)
- [Pick-and-place CSV](PickAndPlace_PCB_Smart-soil-and-ai-ph-advisory-system_3_2026-12-03.csv)

The EasyEDA fabrication dialog screenshot supplied during the 3 December review showed **121.67 × 70.82 mm**, 2 layers and 5 boards. Reconfirm this in the live EasyEDA fabrication dialog before manufacturing.

## Manufacturing status

A current Gerber ZIP is not present in this repository directory at this revision. Generate a fresh Gerber ZIP from the same final PCB document after the checks below. The OBJ ZIP is a 3D geometry export and cannot be submitted to a PCB manufacturer as Gerber data.

## Preliminary mechanical review

The pick-and-place file lists BT1, J4, LED1, LED2, LS1, MCU1, R1–R4 and U1–U4. Its component coordinates are useful for initial layout, but they do not provide reliable component heights or verify the physical dimensions of the purchased modules.

Before drawing a fitted enclosure, measure or obtain datasheets for:
- ESP32 development board outline, height, header spacing and USB-C connector position.
- OLED glass/window dimensions, PCB dimensions, header location and viewing direction.
- Actual pH interface module outline, potentiometer/probe connector positions and cable bend radius.
- Actual moisture probe dimensions and cable connector.
- DS18B20 cable connector and strain relief.
- Battery holder dimensions, cell insertion direction and access.
- Buzzer and LED heights.
- PCB thickness, mounting-hole centres and hole diameters.

## Preliminary electrical/mechanical blockers

- Reconcile the 2 December BOM against the 3 December pick-and-place export. They currently have inconsistent designators and footprint descriptions.
- Confirm that the 18650 footprint corresponds to the actual holder/connector hardware.
- Confirm whether the pH and moisture sensor footprints represent complete modules, connectors or probe PCBs.
- Confirm the exact ESP32 board before fixing the USB-C opening.
- Run and save ERC/DRC reports; a DRC pass alone does not establish electrical correctness.

## Enclosure design plan

The intended enclosure should have:
1. A main electronics compartment with PCB standoffs and screw access.
2. A front window/opening aligned to the OLED display.
3. An unobstructed USB-C access cutout, with room for the cable plug.
4. Separate cable exits for the pH probe, soil-moisture probe and temperature probe, with strain relief.
5. Battery-holder access and enough clearance to remove/replace the cell safely.
6. Ventilation/thermal clearance where needed, while shielding the electronics from splashes.
7. No part of the case covering the active sensing area of the soil-moisture probe or exposing the pH electronics to soil/water.

The enclosure is **not yet designed or verified**. Do not order a print until the editable EasyEDA project and physical component measurements have been checked. Export each enclosure part and the assembled case as STEP; keep STL/3MF as print formats.
