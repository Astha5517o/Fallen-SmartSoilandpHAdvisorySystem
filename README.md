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
<img width="836" height="418" alt="image" src="https://github.com/user-attachments/assets/706b3891-7a0d-49c2-a471-cb0c872c01cb" />

- [Schematic notes and pending checks](hardware/schematic/README.md)

### PCB

<img width="556" height="478" alt="image" src="https://github.com/user-attachments/assets/306148a9-a2e7-4be2-b697-3deeddada427" />
<img width="484" height="386" alt="image" src="https://github.com/user-attachments/assets/77fc4519-3130-49aa-80ea-1727bf1d8125" />


- [PCB design notes](hardware/Pcb/README.md)
- [Hardware overview](hardware/README.md)
- [Bill of Materials](hardware/BOM.csv)

  ## 3D assemble

<img width="415" height="444" alt="image" src="https://github.com/user-attachments/assets/623955ae-d608-4558-8964-4d8596168cb9" />

  <img width="495" height="506" alt="image" src="https://github.com/user-attachments/assets/d16251d1-3c01-4214-9a34-a23602992913" />
<img width="461" height="478" alt="image" src="https://github.com/user-attachments/assets/443e2649-2673-414f-a4d1-22a26749b2f5" />


## Funding scope and bill of materials

The funding request is for the project's own PCB fabrication and the design-specific parts that are needed to assemble and test that board. It is not a request to purchase the entire prototype or to fund ready-made development/interface/power modules as custom PCB components.

The ESP32 development board, pH interface module, and solar charging/power module are off-the-shelf modules and are identified as such in the hardware BOM; they are excluded from the custom PCB funding scope. The hardware BOM is a prototype inventory list, not the funding-cost total. Please use the separately submitted funding BOM (USD $60.38) as the requested amount, and reconcile its individual lines to that total before submission.

## Work log and evidence

For review, log work sessions with the date, actual duration, specific task, outcome, and evidence (such as a design screenshot, test result, file/commit, or photograph). Do not estimate or claim hours that were not actually spent and recorded.


## Funding BOM

The funding-specific BOM is at [`bom.csv`](bom.csv) and totals **USD $60.38**. It is limited to custom PCB fabrication and excludes ready-made modules (ESP32 development board, pH interface module, and solar power/charging module). The separate [`hardware/BOM.csv`](hardware/BOM.csv) is the overall prototype inventory and is not the funding BOM.

## Journal

See [`progress/project-journal.md`](progress/project-journal.md) for evidence-linked reconstructed project notes. Reconstructed notes are not represented as tracked hours; only verified actual time should be entered as tracked.
