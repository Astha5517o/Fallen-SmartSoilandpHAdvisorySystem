from build123d import *

L,W,H = 180.0,84.0,38.0
wall,floor_t,lid_t = 2.5,4.0,2.5
pcb_x,pcb_y = 6.0,6.0

outer = Box(L,W,H,align=(Align.MIN,Align.MIN,Align.MIN))
inner = Pos(wall,wall,floor_t) * Box(L-2*wall,W-2*wall,H-floor_t,align=(Align.MIN,Align.MIN,Align.MIN))
base = outer - inner

mounts=[(pcb_x+57.795,pcb_y+37.036+0.4572),(pcb_x+81.250,pcb_y+37.036+0.4572),(pcb_x+57.795,pcb_y+13.236+0.4572),(pcb_x+81.295,pcb_y+13.236+0.4572)]
for x,y in mounts:
    base += Pos(x,y,floor_t)*Cylinder(4.0,3.0,align=(Align.CENTER,Align.CENTER,Align.MIN))
    base -= Pos(x,y,floor_t-0.2)*Cylinder(1.15,4.0,align=(Align.CENTER,Align.CENTER,Align.MIN))

# Capacitive sensor blade slot aligned beneath the PCB three-pin sensor header.
moisture_x = pcb_x + 58.014
moisture_y = pcb_y + 4.953
base -= Pos(moisture_x-13.5, moisture_y-2.25, -1)*Box(27,4.5,floor_t+2,align=(Align.MIN,Align.MIN,Align.MIN))
# DS18B20 cable exit immediately beside the moisture sensor opening.
temp_x = moisture_x + 20.0
temp_y = moisture_y
base -= Pos(temp_x,temp_y,-1)*Cylinder(2.0,floor_t+2,align=(Align.CENTER,Align.CENTER,Align.MIN))
# Separate pH probe access near the PCB pH interface end.
base -= Pos(-1,pcb_y+67.284,18)*Rot(0,90,0)*Cylinder(6.0,wall+2,align=(Align.CENTER,Align.CENTER,Align.MIN))
for y in (47,65):
    base -= Pos(L-wall-1,y,15.5)*Box(wall+2,10,7,align=(Align.MIN,Align.MIN,Align.MIN))
for y in (58,72):
    base -= Pos(L-wall-1,y,28)*Rot(0,90,0)*Cylinder(0.9,wall+2,align=(Align.CENTER,Align.CENTER,Align.MIN))
base -= Pos(-1,51,15)*Box(wall+2,12,5,align=(Align.MIN,Align.MIN,Align.MIN))
base -= Pos(110,W-wall-1,22)*Rot(90,0,0)*Cylinder(2.2,wall+2,align=(Align.CENTER,Align.CENTER,Align.MIN))

cradle=Pos(150,6,floor_t)*Box(27,72,23,align=(Align.MIN,Align.MIN,Align.MIN))
battery_pocket=Pos(153.3,8.5,floor_t+2.2)*Box(20.4,67,21,align=(Align.MIN,Align.MIN,Align.MIN))
base += cradle-battery_pocket

case_pts=[(7,7),(L-7,7),(7,W-7),(L-7,W-7)]
for x,y in case_pts:
    base += Pos(x,y,floor_t)*Cylinder(3.7,H-floor_t-1,align=(Align.CENTER,Align.CENTER,Align.MIN))
    base -= Pos(x,y,floor_t-0.2)*Cylinder(1.25,H-floor_t+1,align=(Align.CENTER,Align.CENTER,Align.MIN))

lid=Pos(0,0,H)*Box(L,W,lid_t,align=(Align.MIN,Align.MIN,Align.MIN))
lid -= Pos(67,35,H-1)*Box(30,16,lid_t+2,align=(Align.MIN,Align.MIN,Align.MIN))
for x in (57,78):
    lid -= Pos(x,61,H-1)*Cylinder(2,lid_t+2,align=(Align.CENTER,Align.CENTER,Align.MIN))
lid -= Pos(150,6,H-1)*Box(27,72,lid_t+2,align=(Align.MIN,Align.MIN,Align.MIN))
for x,y in case_pts:
    lid -= Pos(x,y,H-1)*Cylinder(1.5,lid_t+2,align=(Align.CENTER,Align.CENTER,Align.MIN))

hatch=Pos(150.3,6.3,H)*Box(26.4,71.4,lid_t,align=(Align.MIN,Align.MIN,Align.MIN))
badge=Pos(8,8,H+lid_t)*Box(28,12,2.0,align=(Align.MIN,Align.MIN,Align.MIN))
lid = lid + badge

emit_part("enclosure_base",base,material="PETG")
emit_part("main_lid_with_logo_badge",lid,material="PETG")
emit_part("removable_18650_hatch",hatch,material="PETG")
