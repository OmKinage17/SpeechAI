
"""Render Figure 4.2 as SVG and a 300 dpi, A4-width PNG.

Run with Python and Pillow from any directory. Node text and edge coordinates
below are the editable diagram definition. Times New Roman is used for PNG
rendering when installed on Windows. Liberation Serif is also supported.
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAME = "Figure_4_2_DFD_Level_1"
WIDTH, HEIGHT = 1230, 1520
SCALE = 2.0
FONT = next(path for path in (
    Path("C:/Windows/Fonts/times.ttf"),
    Path("/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"),
) if path.is_file())
im = Image.new("RGB", (round(WIDTH*SCALE), round(HEIGHT*SCALE)), "white")
draw = ImageDraw.Draw(im)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="8.2in" height="10.1333in" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
    '<title id="title">Figure 4.2. SpeechAI Level 1 Data Flow Diagram</title>',
    '<desc id="desc">Five SpeechAI processes exchange learner requests, provider responses and data from eight stores.</desc>',
    '<rect width="1230" height="1520" fill="white"/>',
]

def scaled(points):
    return [(round(x*SCALE), round(y*SCALE)) for x, y in points]

def text(x,y,lines,size=21,align="middle"):
    font=ImageFont.truetype(str(FONT),round(size*SCALE))
    step=size*1.12
    for i,line in enumerate(lines):
        pos=y+(i-(len(lines)-1)/2)*step
        svg.append(f'<text x="{x}" y="{pos:.2f}" text-anchor="{align}" dominant-baseline="central" font-family="Times New Roman, Liberation Serif, serif" font-size="{size}" fill="black">{escape(line)}</text>')
        draw.text((x*SCALE,pos*SCALE),line,font=font,fill="black",anchor={"middle":"mm","start":"lm","end":"rm"}[align])

def arrow(*points,dashed=False):
    import math
    x,y=points[-1]
    px,py=points[-2]
    length=math.hypot(x-px,y-py)
    ux,uy=(x-px)/length,(y-py)/length
    bx,by=x-11*ux,y-11*uy
    head=[(x,y),(bx-4.6*uy,by+4.6*ux),(bx+4.6*uy,by-4.6*ux)]
    shaft=points[:-1]+((bx,by),)
    coords=" ".join(f"{a:.2f},{b:.2f}" for a,b in shaft)
    dash=' stroke-dasharray="6 5"' if dashed else ""
    svg.append(f'<polyline points="{coords}" fill="none" stroke="black" stroke-width="1.8"{dash}/>')
    if dashed:
        for (sx,sy),(ex,ey) in zip(shaft,shaft[1:]):
            distance=math.hypot(ex-sx,ey-sy)
            for n in range(0,math.ceil(distance),11):
                end=min(n+6,distance)
                draw.line(scaled([(sx+(ex-sx)*n/distance,sy+(ey-sy)*n/distance),(sx+(ex-sx)*end/distance,sy+(ey-sy)*end/distance)]),fill="black",width=round(1.8*SCALE))
    else:
        draw.line(scaled(shaft),fill="black",width=round(1.8*SCALE),joint="curve")
    svg.append('<polygon points="'+" ".join(f"{a:.2f},{b:.2f}" for a,b in head)+'" fill="black"/>')
    draw.polygon(scaled(head),fill="black")

def entity(x,y,w,h,label):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="black" stroke-width="1.8"/>')
    draw.rectangle(scaled([(x,y),(x+w,y+h)]),fill="white",outline="black",width=round(1.8*SCALE))
    text(x+w/2,y+h/2,[label],23)

from math import sqrt

CENTER = 554
RADIUS = 66

def store(cx, y, title, read, write):
    left,right=cx-113,cx+113
    coords=[(right,y),(left,y),(left,y+37),(right,y+37)]
    svg.append('<polyline points="'+' '.join(f"{a},{b}" for a,b in coords)+'" fill="none" stroke="black" stroke-width="1.6"/>')
    draw.line(scaled(coords),fill="black",width=round(1.6*SCALE))
    text(cx,y+18,[title],18)
    details=(["Read: "+read] if read else [])+(["Write: "+write] if write else [])
    for i,line in enumerate(details):
        text(cx,y+56+22*i,[line],16)

def row(y, number, name, request, response, stores, providers=()):
    x=CENTER
    r=RADIUS
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="black" stroke-width="1.8"/>')
    draw.ellipse(scaled([(x-r,y-r),(x+r,y+r)]),fill="white",outline="black",width=round(1.8*SCALE))
    text(x,y,[number]+name,20)
    entity(18,y-37,140,74,"E1  Learner")
    reach=sqrt(r*r-19*19)
    arrow((158,y-19),(x-reach,y-19))
    arrow((x-reach,y+19),(158,y+19))
    text(322,y-38,request,17)
    text(322,y+41,response,17)
    # Provider request and response routes occupy separate parallel tracks.
    for i,(label,prompt,reply) in enumerate(providers):
        rank=i-(len(providers)-1)/2
        py=y+rank*81
        offset=rank*30
        bend=692-abs(rank)*36
        entity(1028,py-29,181,58,label)
        for side,caption in [(-1,prompt),(1,reply)]:
            dy=offset+side*5
            origin=(x+sqrt(r*r-dy*dy),y+dy)
            end=(1028,py+side*10)
            elbow=bend+side*(5 if rank<0 else -5)
            route=(origin,(elbow,y+dy),(elbow,end[1]),end)
            arrow(*(route if side==-1 else route[::-1]))
            text(862,py+side*24,[caption],16)
    # Reads run upward into the process. Writes run downward into the store.
    for i,(title,read,write) in enumerate(stores):
        rank=i-(len(stores)-1)/2
        sx=x+rank*235+(45 if len(stores)==5 else 0)
        offset=rank*(89/max(1,len(stores)-1))
        for direction,exists in [(-1,read),(1,write)]:
            if not exists:
                continue
            shift=direction*4 if read and write else 0
            port=x+offset+shift
            origin=(port,y+sqrt(r*r-(port-x)**2))
            ey=y+125
            lane=y+96+(20 if len(stores)==5 else 0)-abs(rank)*14+shift*(1 if rank<0 else -1)
            route=(origin,(port,lane),(sx+shift,lane),(sx+shift,ey)) if sx!=x else (origin,(sx+shift,ey))
            arrow(*(route if direction==1 else route[::-1]))
        store(sx,y+125,title,read,write)

row(85,"1.0",["Account","access"],["Credentials and profile"],["Registration status, token or error"],
    [("D1  Users","account record","new account")])
row(370,"2.0",["Practice","content"],["Drill, passage or TTS request"],["Exercises, passage, MP3 or error"],
    [("D2  Exercises","drill definitions",None)],
    [("E2  Gemini","Passage prompt","Generated passage"),("E3  Groq","Passage prompt","Generated passage"),("E4  Edge TTS","Text and voice","Synthesized audio")])
row(668,"3.0",["Speech","analysis"],["Audio, target, drill and optional token"],["Speech scores, feedback or error"],
    [("D1  Users","streak and date","updated streak and date"),("D2  Exercises","triggers and feedback",None),("D3  Analysis sessions",None,"audio result"),("D6  Temporary media","upload and WAV","upload and WAV"),("D8  Model artifacts","checkpoint and scaler",None)],
    [("E2  Gemini","Audio coaching prompt","Coaching text"),("E3  Groq","Audio coaching prompt","Coaching text")])
row(963,"4.0",["Video","analysis"],["Video, job, history or delete request"],["Job ID, status, report, deletion or error"],
    [("D4  Video sessions","job or report","job, result or deletion"),("D6  Temporary media","video, WAV and frames","video, WAV and frames"),("D7  Video cache","job state and results","job state and results")],
    [("E2  Gemini","Video coaching prompt","Coaching text")])
row(1248,"5.0",["Progress","reporting"],["Progress request and optional token"],["History, analytics or error"],
    [("D1  Users","practice streak",None),("D3  Analysis sessions","audio and drill history",None),("D4  Video sessions","completed video reports",None),("D5  Practice sessions","legacy practice history",None)])
text(615,1480,["Repeated identifiers refer to the same entity or data store."],17)
svg.append("</svg>")
for directory in ("PNG","SVG"):
    (ROOT/directory).mkdir(parents=True,exist_ok=True)
(ROOT/"SVG"/f"{NAME}.svg").write_text("\n".join(svg),encoding="utf-8")
im.save(ROOT/"PNG"/f"{NAME}.png",dpi=(300,300))





