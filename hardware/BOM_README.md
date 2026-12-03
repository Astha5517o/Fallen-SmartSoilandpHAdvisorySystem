# SMART SOIL procurement BOM

This is the component-purchasing BOM for the physical prototype. It is separate from the Fallen funding BOM at the repository root (bom.csv), which is limited to custom PCB fabrication and should not be used to claim funding for ready-made modules.

## Sourcing and price basis

- Electronic components are sourced from Quartz Components where a matching product was found.
- The ESP32 USB Type-C candidate is sourced from Robosap: [ESP32 Type-C CP2102 30-pin board](https://robosap.in/product/esp32-type-c-cp2102-30-pin-dev-board-dual-core-wifibt/), SKU ri-4546, listed at ₹414.18 including GST, with 9 units shown in stock when checked on 3 December 2026.
- The pH calibration set is sourced separately from TOBOIDS because a matching Quartz Components buffer set was not found in the search performed.
- Listed product prices were checked on 3 December 2026. They are estimates, not a checkout quote. Shipping and price/stock changes are excluded.
- The TOBOIDS pH buffer set is ₹472 including GST.
- The currently priced rows total ₹2,530.18 for the listed purchase pack quantities, excluding shipping and any other checkout charges. This includes the ESP32 candidate at ₹414.18.

## PCB and PCBA cost tracking

The procurement CSV now has separate blank columns for PCB fabrication, PCBA assembly, stencil, assembly setup, shipping, taxes, customs/import charges, other costs and landed total. Fill these only after obtaining actual manufacturer quotes. Do not estimate or invent them.

## Purchase blockers and compatibility checks

1. **ESP32 USB Type-C:** Robosap lists a 30-pin ESP32 development board with USB Type-C and CP2102. It is a sourcing candidate, not yet confirmed mechanically compatible. The seller states board revisions may vary. Before purchase, compare the exact board outline, length/width, header row spacing, pin order and USB-C connector position with the EasyEDA footprint. Ask the seller for a dimensioned drawing or clear top/bottom photos if needed.
2. **pH module:** MOD-QC3432 includes the module and probe; its listing specifies 0–5V analog output. Protect/scale the signal so the ESP32 ADC is never overdriven.
3. **DS18B20:** the selected item is a cabled waterproof probe, not a bare TO-92 device. The PCB connector/termination must be corrected or verified.
4. **Buzzer:** the selected Quartz part is a 2-pin wired buzzer, not a 3-pin module. Confirm the PCB footprint.
5. **Battery holder:** confirm actual holder dimensions and terminal placement. The holder is not a battery cell and does not provide charging or protection.
6. **XC6206:** keep on hold until the battery/power design is reviewed; do not assume it can power ESP32 current peaks.
7. **Resistors:** the selected 220Ω and 4.7kΩ items are 0603 SMD, matching the PCB resistor footprint.
8. Confirm all actual modules and physical dimensions before ordering or designing the enclosure.
