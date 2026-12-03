# SMART SOIL procurement BOM

This is the component-purchasing BOM for the physical prototype. It is separate from the Fallen funding BOM at the repository root (bom.csv), which is limited to custom PCB fabrication and should not be used to claim funding for ready-made modules.

## Sourcing and price basis

- Electronic components are sourced from Quartz Components where a matching product was found.
- The pH calibration set is sourced separately from TOBOIDS because a matching Quartz Components buffer set was not found in the search performed.
- Listed product prices were checked on 3 December 2026. They are estimates, not a checkout quote. Shipping and price/stock changes are excluded.
- The TOBOIDS pH buffer set is ₹472 including GST.
- Priced items total ₹2,116 for the listed purchase pack quantities, excluding the ESP32 USB Type-C board and regulator, both on hold.

## Purchase blockers and compatibility checks

1. **ESP32 USB Type-C:** Quartz's matching 30-pin ESP32-WROOM-32 listing DVB-QC3168 is explicitly Micro-USB. The 30-pin Type-C expansion board is sold out and is not the ESP32 board. Do not buy an ESP32-S3 or Micro-USB substitute without checking the PCB footprint, pinout and physical fit.
2. **pH module:** MOD-QC3432 includes the module and probe; its listing specifies 0–5V analog output. Protect/scale the signal so the ESP32 ADC is never overdriven.
3. **DS18B20:** the selected item is a cabled waterproof probe, not a bare TO-92 device. The PCB connector/termination must be corrected or verified.
4. **Buzzer:** the selected Quartz part is a 2-pin wired buzzer, not a 3-pin module. Confirm the PCB footprint.
5. **Battery holder:** confirm actual holder dimensions and terminal placement. The holder is not a battery cell and does not provide charging or protection.
6. **XC6206:** keep on hold until the battery/power design is reviewed; do not assume it can power ESP32 current peaks.
7. **Resistors:** the selected 220Ω and 4.7kΩ items are 0603 SMD, matching the PCB resistor footprint.
8. Confirm all actual modules and physical dimensions before ordering or designing the enclosure.
