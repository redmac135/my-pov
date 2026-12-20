import cairocffi as cairo, math
from PIL import Image
SRC='/mnt/user-data/uploads/my-pov/hardware/bookfold/images/final/lid_off/bookfold_assembly_top.png'
OUT='/home/claude/gen/bookfold_wiring_layout.png'
img=Image.open(SRC).convert('RGBA'); W,H=img.size
TOP=230
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H+TOP)
ctx=cairo.Context(surf)
# background render
tmp='/home/claude/gen/_bg.png'; img.save(tmp)
ctx.set_source_rgb(0.93,0.93,0.93); ctx.paint()
bg=cairo.ImageSurface.create_from_png(tmp); ctx.set_source_surface(bg,0,TOP); ctx.paint()
S=7.225; X0=1822.4; Y0=975.5+230
P=lambda x,z:(X0+S*x, Y0+S*z)
RED=(0.86,0.15,0.15); BLK=(0.12,0.12,0.12); YEL=(0.95,0.72,0.05); WHT=(0.97,0.97,0.97)
BLU=(0.15,0.45,0.9); GRN=(0.15,0.65,0.3); ORA=(0.95,0.55,0.15); PUR=(0.55,0.3,0.8)
def path(pts,col,w=2.2,dash=None,outline=True):
    xy=[P(*p) for p in pts]
    for pass_ in ([0] if not outline else [1,0]):
        ctx.new_path(); ctx.move_to(*xy[0])
        for q in xy[1:]: ctx.line_to(*q)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if pass_==1: ctx.set_source_rgba(0,0,0,0.55); ctx.set_line_width(S*w+5); ctx.set_dash([])
        else:
            ctx.set_source_rgb(*col); ctx.set_line_width(S*w)
            ctx.set_dash([S*d for d in dash] if dash else [])
        ctx.stroke()
    ctx.set_dash([])
def offset(pts,d):
    # offset a polyline sideways by d mm (simple per-segment normal average)
    out=[]
    for i,p in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]
        dx,dz=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dz) or 1
        out.append((p[0]-dz/L*d, p[1]+dx/L*d))
    return out
def bundle(pts,cols,w=1.1,gap=1.35):
    n=len(cols)
    for i,c in enumerate(cols): path(offset(pts,(i-(n-1)/2)*gap),c,w)
def box(x1,z1,x2,z2,fill,alpha=0.92,label=None,fs=30,tc=(1,1,1)):
    a=P(x1,z1); b=P(x2,z2)
    ctx.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]); ctx.set_source_rgba(*fill,alpha); ctx.fill_preserve()
    ctx.set_source_rgb(0.1,0.1,0.1); ctx.set_line_width(3); ctx.stroke()
    if label: text((a[0]+b[0])/2,(a[1]+b[1])/2,label,fs,tc,center=True)
def text(x,y,s,fs=34,col=(0.1,0.1,0.1),center=False,bold=False):
    ctx.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(fs)
    lines=s.split('\n'); lh=fs*1.22
    for i,l in enumerate(lines):
        e=ctx.text_extents(l)
        xx=x-e[2]/2-e[0] if center else x
        yy=y+(i-(len(lines)-1)/2)*lh+fs*0.35 if center else y+i*lh
        ctx.move_to(xx,yy); ctx.set_source_rgb(*col); ctx.show_text(l)
def zip_tie(x,z,ang=0):
    cx,cy=P(x,z); ctx.save(); ctx.translate(cx,cy); ctx.rotate(math.radians(ang))
    ctx.rectangle(-S*0.9,-S*3.2,S*1.8,S*6.4); ctx.set_source_rgb(0.05,0.05,0.05); ctx.fill()
    ctx.rectangle(-S*1.6,S*2.2,S*3.2,S*2.0); ctx.fill()
    ctx.restore()
def tape(x1,z1,x2,z2):
    a=P(x1,z1); b=P(x2,z2)
    ctx.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]); ctx.set_source_rgba(0.85,0.55,0.1,0.6); ctx.fill()
def callout(x,z,tx,ty,s,fs=32):
    cx,cy=P(x,z)
    ctx.move_to(cx,cy); ctx.line_to(tx,ty); ctx.set_source_rgb(0.25,0.25,0.25); ctx.set_line_width(2.5); ctx.stroke()
    ctx.arc(cx,cy,6,0,2*math.pi); ctx.fill()
    left = tx<cx
    ctx.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(fs)
    w=max(ctx.text_extents(l)[4] for l in s.split('\n'))
    text(tx-w-12 if left else tx+12, ty-fs*0.2, s, fs)

# ---------------- camera ribbon (under everything) ----------------
rib=[(73,-12),(60,-6),(48,0),(12,0),(-12.5,0)]
xy=[P(*p) for p in rib]
ctx.new_path(); ctx.move_to(*xy[0]); [ctx.line_to(*q) for q in xy[1:]]
ctx.set_source_rgba(0.95,0.6,0.15,0.55); ctx.set_line_width(S*13); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
# accordion fold marks under FC
for xf in (20,26,32,38):
    a=P(xf,-6.5); b=P(xf,6.5); ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(0.6,0.3,0,0.9); ctx.set_line_width(3); ctx.stroke()

# ---------------- motor wires ----------------
mot=[ # motor centre, port x, side sign
 ((-43,74),-56,1),((43,74),56,1),((-43,-74),-56,-1),((43,-74),56,-1)]
pad={(-56,1):(14,16),(56,1):(46,16),(-56,-1):(14,-16),(56,-1):(46,-16)}
for (mx,mz),px,sg in mot:
    hub=(mx,mz-sg*11)
    route=[hub,(mx,sg*36),(mx,sg*31.5),(px,sg*31.5),(px,sg*28.5)]
    bundle(route,[BLK,BLU,(0.55,0.55,0.55)],w=1.0,gap=1.2)
    # slack loop over hinge
    cx,cy=P(px,sg*27.2); ctx.new_path(); ctx.arc(cx,cy,S*3.0,0,2*math.pi)
    ctx.set_source_rgb(0.2,0.2,0.2); ctx.set_line_width(S*1.6); ctx.stroke()
    ctx.arc(cx,cy,S*3.0,0,2*math.pi); ctx.set_source_rgb(0.3,0.4,0.85); ctx.set_line_width(S*0.9); ctx.stroke()
    inside=[(px,sg*24.5),(px,sg*23),(px,sg*22),pad[(px,sg)]] if px>0 else \
           [(px,sg*24.5),(px,sg*23),(10,sg*23),pad[(px,sg)]]
    bundle(inside,[BLK,BLU,(0.55,0.55,0.55)],w=1.0,gap=1.2)
    zip_tie(mx,sg*45,90); zip_tie(mx-6 if px<0 else mx+6,sg*31.5,0)

# ---------------- FC and battery ----------------
# XT30 lead from lid hole (-16,0) to FC battery pads
box(-21,-3,-11,3,(0.95,0.8,0.1),label='XT30',fs=24,tc=(0.1,0.1,0.1))
path([(-11,-1.3),(0,-1.3),(0,-5),(12.5,-5)],BLK,1.6)
path([(-11,1.3),(4,1.3),(4,5),(12.5,5)],RED,1.6)
zip_tie(2,0,0)
# capacitor across pads
box(5,8,12,19,(0.15,0.15,0.4),label='cap',fs=20)
path([(10,8),(12.5,5)],RED,0.8,outline=False)
# BEC
box(-5,-20,5,-7,(0.2,0.55,0.25),label='BEC',fs=24)
path([(12.5,-5),(8,-6),(5,-9)],BLK,0.9); path([(12.5,5),(9,2),(8,-11),(5,-12)],RED,0.9)
# BEC 5V -> Pi pin 2 / 6
path([(-5,-17),(-69.1,-17),(-69.1,-12.7)],RED,0.9)
path([(-5,-15.5),(-64.0,-15.5),(-64.0,-12.7)],BLK,0.9)
# UART Pi pins 8/10 -> FC
path([(-61.5,-12.7),(-61.5,-20.3),(9,-20.3),(15,-11)],YEL,0.8)
path([(-59.0,-12.7),(-59.0,-18.8),(10.5,-18.8),(16.5,-10)],WHT,0.8)
# receiver RP1
box(60,3,69,13,(0.3,0.3,0.32),label='RX',fs=24)
bundle([(60,8),(48,8)],[RED,BLK,YEL,WHT],w=0.6,gap=1.0)
path([(69,10),(71,16),(71,23)],(0.1,0.1,0.1),0.5,outline=False)
tape(69,17,73,24)
# GPS cable from lid hole (-45,0) to FC GPS port
box(-48,-2,-42,2,(0.4,0.4,0.4))
bundle([(-45,2),(-40,10),(-20,12),(20,12),(30,11),(36,13)],[RED,BLK,YEL,WHT,GRN,BLU],w=0.5,gap=0.7)
zip_tie(16,12,0)
# LED from Pi pins 4(5V),12(DIN),14(GND) to rear hole
bundle([(-56.4,-12.7),(-60,-15.5),(-80,-15.5),(-86,-5),(-88.5,0)],[RED,GRN,BLK],w=0.6,gap=0.9)

# ---------------- title, legend, callouts ----------------
text(70,90,'Book-fold drone: wiring layout (top view, lid off, to scale)',54,(0.08,0.08,0.08),bold=True)
text(70,160,'Drawn over the SolidWorks top view (front = right). The lid carries the battery and GPS; their leads drop through the lid holes, shown as small boxes. Wire positions are a suggested layout, not modelled parts.',30,(0.3,0.3,0.3))
lx,ly=70,420
items=[(BLK,'Motor phase wires (3 per motor), slack loop at the hinge'),(RED,'Battery + / 5 V'),(BLK,'Battery - / GND'),
       (YEL,'Signal TX'),(WHT,'Signal RX'),(GRN,'LED data / GPS SDA'),(ORA,'Camera ribbon, flat on the floor')]
text(lx,ly-40,'Legend',36,bold=True)
for i,(c,s) in enumerate(items):
    y=ly+i*58
    ctx.rectangle(lx,y,70,16); ctx.set_source_rgb(0,0,0); ctx.fill()
    ctx.rectangle(lx+2,y+2,66,12); ctx.set_source_rgb(*c); ctx.fill()
    text(lx+90,y+18,s,30)
y=ly+len(items)*58+10
ctx.rectangle(lx+25,y-6,13,46); ctx.set_source_rgb(0.05,0.05,0.05); ctx.fill(); text(lx+90,y+24,'Zip tie (2 mm)',30)
y+=70; ctx.rectangle(lx,y,70,30); ctx.set_source_rgba(0.85,0.55,0.1,0.6); ctx.fill(); text(lx+90,y+24,'Kapton / foam tape',30)

R=2560; Lx=1120
CL=[(43,-45,'R','Motor wires zip-tied to the spoke\nand strut, 2 zip ties per motor'),
(56,-24.5,'R','Through the wall port (8 x 5 mm),\nthen along the wall to the FC motor pads'),
(30,-3,'R','Camera ribbon runs flat under\nthe FC; fold the extra length'),
(8.5,14,'R','470 uF capacitor across the\nbattery pads (if not in the box)'),
(61,8,'R','ExpressLRS receiver on foam tape,\nantenna taped up the front wall'),
(16,12,'R','Zip tie the GPS lead to the battery lead'),
(-56,-27.2,'L','Slack loop over the hinge: leave\n~25 mm so folding never pulls'),
(-30,-19.5,'L','Pi UART: pin 8 TX, pin 10 RX\nto an FC UART (MAVLink)'),
(0,-16,'L','BEC (5 V) on foam tape: feeds\nPi pins 2 (5 V) and 6 (GND)'),
(-45,0,'L','GPS lead drops through the lid\nhole to the FC GPS port'),
(-16,0,'L','XT30 pigtail drops through the\nlid hole to the FC battery pads'),
(-88,0,'L','Status LED: 5 V, GND, data\n(GPIO18) out the rear hole'),
]
for side in 'LR':
    items=sorted([c for c in CL if c[2]==side],key=lambda c:P(c[0],c[1])[1])
    lasty=-1e9
    for x,z,_,t in items:
        n=t.count('\n')+1; h=n*32*1.25
        ty=max(P(x,z)[1], lasty+h/2+30)
        callout(x,z,R if side=='R' else Lx,ty,t,32)
        lasty=ty+h/2
text(R,1850,'Order of work: motors and XT30 first,\nthen BEC, Pi, receiver, GPS, LED.\nCheck for shorts with the multimeter\nand use the smoke stopper on first power-up.',30,(0.2,0.2,0.2))
surf.write_to_png(OUT); print('ok',W,H)
