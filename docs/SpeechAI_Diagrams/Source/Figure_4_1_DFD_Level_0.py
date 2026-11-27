
"""Render Figure 4.1 as SVG and a 300 dpi, A4-width PNG.

Run with Python and Pillow from any directory. Node text and edge coordinates
below are the editable diagram definition. Times New Roman is used for PNG
rendering when installed on Windows. Liberation Serif is also supported.
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAME = "Figure_4_1_DFD_Level_0"
WIDTH, HEIGHT = 1270, 620
SCALE = 2.4
FONT = next(path for path in (
    Path("C:/Windows/Fonts/times.ttf"),
    Path("/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"),
) if path.is_file())
im = Image.new("RGB", (round(WIDTH*SCALE), round(HEIGHT*SCALE)), "white")
draw = ImageDraw.Draw(im)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="10.16in" height="4.96in" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
    '<title id="title">Figure 4.1. SpeechAI Context Diagram</title>',
    '<desc id="desc">Learner and provider data exchanges across the SpeechAI system boundary.</desc>',
    '<rect width="1270" height="620" fill="white"/>',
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

cx,cy,r=616,310,91
svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="black" stroke-width="1.8"/>')
draw.ellipse(scaled([(cx-r,cy-r),(cx+r,cy+r)]),fill="white",outline="black",width=round(1.8*SCALE))
text(cx,cy,["0.0","SpeechAI"],30)
entity(20,257,150,106,"E1  Learner")
entity(1060,50,190,93,"E2  Gemini")
entity(1060,265,190,90,"E3  Groq")
entity(1060,477,190,93,"E4  Edge TTS")

# Chord intersections anchor arrowheads precisely on the circular boundary.
def rim(offset,side):
    return (cx + side*(r*r-offset*offset)**0.5, cy+offset)

arrow((170,285),rim(-25,-1))
text(345,204,["Credentials, profile and session token","Practice and reference audio requests","Audio recording, target and drill","Video upload, status, history or deletion request","Progress report request"],18)
arrow(rim(25,-1),(170,335))
text(345,416,["Account status or token","Exercises, passages and reference audio","Speech scores and feedback","Video status, report or deletion outcome","Session history, analytics or errors"],18)

arrow(rim(-74,1),(713,236),(713,84),(1060,84))
text(885,49,["Passage generation prompt or","audio / video coaching prompt"],19)
arrow((1060,112),(740,112),(740,258),rim(-52,1))
text(901,143,["Generated passage or coaching text"],18)

arrow(rim(-15,1),(1060,295))
text(885,268,["Passage or audio coaching prompt"],19)
arrow((1060,325),rim(15,1))
text(885,349,["Generated passage or coaching text"],18)

arrow(rim(52,1),(740,362),(740,503),(1060,503))
text(900,480,["Reference text and voice selection"],19)
arrow((1060,543),(713,543),(713,384),rim(74,1))
text(885,569,["Synthesized reference audio"],19)
svg.append("</svg>")
for directory in ("PNG","SVG"):
    (ROOT/directory).mkdir(parents=True,exist_ok=True)
(ROOT/"SVG"/f"{NAME}.svg").write_text("\n".join(svg),encoding="utf-8")
im.save(ROOT/"PNG"/f"{NAME}.png",dpi=(300,300))



