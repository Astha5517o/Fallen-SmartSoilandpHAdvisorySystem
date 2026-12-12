# What is SMART SOIL – Soil & pH Advisory System and How to use it:

It is a device which is uses different sensors such as soil moisture , temperature and ph sesnsor to gather data of the farm then send it to the ESP32 from it data transfers to the app I build farmerbuddy which uses the live data and make the advisory and consultant system work. And the oled system embeded in it allows farmer to feel it like a empathetical companion. This makes the device more genuine and the feautres in app make this project even more stronger. You can see app and its features here: https://farmerbuddy.ai.studio

## Why I made it?
The farmers have alot of hardships to deal with like soil, plant health and financial issue but they don't have anyone to get a right advice from and then take the next procedures which are safe and based on the real  data of their field. So for all these problem the solution is my device or gadget I am building it allows all live data collected and send to the ai app which runs a advisory and consultant mechanism based on current condition of farm and guide the farmer at each step. I add features such as voice assistant, plant and soil scanning, weather detection and other features to make the farmer to feel free to ask anything and get right steps. So it is not just a gadget it is a Genuine Buddy for the farmer.

## Why I started this

I wanted to make something that can be useful for farmers and also help in avoiding unnecessary irrigation. I first thought about a simple moisture alert device, but later I started adding temperature and pH so that the system can give more context about the soil.

I am still learning electronics and PCB design, so I am documenting the changes and checking the circuit step by step instead of saying that it is already finished.

## Design progress

I used EasyEDA to draw the schematic and create the first PCB layout. I also generated a 3D view to check the placement of the main components.

### Schematic
<img width="621" height="419" alt="image" src="https://github.com/user-attachments/assets/38dc8a89-0010-4ddb-ac85-745e02266d5c" />
<img width="930" height="512" alt="image" src="https://github.com/user-attachments/assets/dc0e6cfb-90b3-403e-bc8f-dcf2998b5d68" />

- [Schematic notes and pending checks](hardware/schematic/README.md)

### PCB

<img width="855" height="440" alt="image" src="https://github.com/user-attachments/assets/d0d653e2-6a62-4a22-a3d1-529dce359578" />


- [PCB design notes](hardware/Pcb/README.md)
- [Hardware overview](hardware/README.md)
- [Bill of Materials](hardware/BOM.csv)

  ## 3D CAD enclosure — Revision 4

**Editable parametric source code:** [FarmerBuddy_Rev4_build123d.py](hardware/CAD/FarmerBuddy_Rev4_build123d.py)

**KernelCAD project (Revision 4):** https://app.kernelcad.com/p/Tofk9WJ5?version=4

The enclosure source defines the base, main lid with branding badge, and removable 18650 battery hatch. It includes openings for the capacitive soil-moisture sensor, adjacent temperature probe, pH probe, OLED, status LEDs, USB-C ports, TP4056 indicator lights, slide switch, and solar-panel lead.

The STEP/STL/GLB exports are available from the KernelCAD project. This Python build123d file is the editable source used to generate the CAD; it is not a native Fusion 360 (.f3d), FreeCAD (.FCStd), or Onshape document.

<img width="831" height="505" alt="image" src="https://github.com/user-attachments/assets/156d517c-5124-4f6c-9212-e9ef83eabf22" />
  


## Funding scope and bill of materials

The funding request is for the project's own PCB fabrication and the design-specific parts that are needed to assemble and test that board. It is not a request to purchase the entire prototype or to fund ready-made development/interface/power modules as custom PCB components.

The ESP32 development board, pH interface module, and solar charging/power module are off-the-shelf modules and are identified as such in the hardware BOM; they are excluded from the custom PCB funding scope. The hardware BOM is a prototype inventory list, not the funding-cost total. Please use the separately submitted funding BOM (USD $60.38) as the requested amount, and reconcile its individual lines to that total before submission.

## Work log and evidence

For review, log work sessions with the date, actual duration, specific task, outcome, and evidence (such as a design screenshot, test result, file/commit, or photograph). Do not estimate or claim hours that were not actually spent and recorded.


## Funding BOM

The funding-specific BOM is at [`bom.csv`] and  **Expected Budgeted Total Price (with buffer): $52.27 USD**. 

## Journal

See [`progress/project-journal.md`](progress/project-journal.md) for evidence-linked reconstructed project notes. Reconstructed notes are not represented as tracked hours; only verified actual time should be entered as tracked.
