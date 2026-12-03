# Schematic

The latest schematic exports in this repository are dated **3 December 2026**:

- [Schematic PDF](Schematic_Smart-soil-and-ai-ph-advisory-system_2026-12-03.pdf)
- [Schematic SVG](Schematic_Smart-soil-and-ai-ph-advisory-system_2026-12-03.svg)
- [Sheet SVG](Sheet_1_2026-12-03.svg)

The editable EasyEDA project backup is stored at [../BackupProjects_astha5517o_personal_1_20261203.zip](../BackupProjects_astha5517o_personal_1_20261203.zip). Open it in EasyEDA and confirm that it contains the same revision as the PCB and schematic exports before making changes.

## Review requirements

- Reconcile the schematic designators and footprints against the 3 December PCB pick-and-place CSV and the 2 December BOM.
- Confirm the exact ESP32 board and actual pin assignments.
- Keep analog sensor signals within the ESP32 ADC input limits; verify the actual pH module's supply and output range.
- Verify the DS18B20 connection and its pull-up resistor against the actual circuit.
- Confirm OLED connector pin order and cable orientation.
- Confirm LED and buzzer drive circuitry and ensure GPIO choices are output-capable.
- Verify battery charging, protection, reverse-polarity protection and regulated supply.
- Run ERC and save the report after the final schematic revision.

The PDF/SVG exports are review documents. The editable EasyEDA source should be treated as the source of truth.
