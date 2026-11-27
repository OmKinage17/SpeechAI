
"""Render Figure 3.1 as SVG and a 300 dpi, landscape PNG.

Run with Python and Pillow from any directory. Node text and edge coordinates
below are the editable diagram definition. Times New Roman is used for PNG
rendering when installed on Windows. Liberation Serif is also supported.
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAME = "Figure_3_1_System_Architecture"
WIDTH, HEIGHT = 1400, 930
SCALE = 2.4
FONT = next(path for path in (
    Path("C:/Windows/Fonts/times.ttf"),
    Path("/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"),
) if path.is_file())
im = Image.new("RGB", (round(WIDTH*SCALE), round(HEIGHT*SCALE)), "white")
draw = ImageDraw.Draw(im)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="11.2in" height="7.44in" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
    '<title id="title">Figure 3.1. SpeechAI System Architecture</title>',
    '<desc id="desc">Browser, FastAPI runtime, external providers, persistent stores and offline training.</desc>',
    '<rect width="1400" height="930" fill="white"/>',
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

def node(x,y,w,h,*lines,diamond=False,size=21):
    left,top=x-w/2,y-h/2
    if diamond:
        points=[(x,top),(left+w,y),(x,top+h),(left,y)]
        coord=" ".join(f"{px},{py}" for px,py in points)
        svg.append(f'<polygon points="{coord}" fill="white" stroke="black" stroke-width="1.8"/>')
        draw.polygon(scaled(points),fill="white")
        draw.line(scaled(points+[points[0]]),fill="black",width=round(1.8*SCALE),joint="curve")
    else:
        svg.append(f'<rect x="{left}" y="{top}" width="{w}" height="{h}" rx="10" fill="white" stroke="black" stroke-width="1.8"/>')
        draw.rounded_rectangle(scaled([(left,top),(left+w,top+h)]),radius=round(10*SCALE),fill="white",outline="black",width=round(1.8*SCALE))
    text(x,y,lines,size)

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

# Draw the runtime boundary first so internal modules remain visible.
svg.append('<rect x="300" y="38" width="708" height="578" fill="white" stroke="black" stroke-width="1.8"/>')
draw.rectangle(scaled([(300,38),(1008,616)]),fill="white",outline="black",width=round(1.8*SCALE))
text(654,68,("FastAPI backend process",),26)
node(654,158,618,104,"HTTP routes","Authentication, practice, TTS and progress reports","Speech analysis and video submission, polling and history")
node(119,158,210,114,"Browser client","React / TypeScript","Capture and playback")
arrow((224,134),(345,134))
arrow((345,181),(224,181))
text(119,78,("HTTP requests and uploads",),17)
text(119,237,("JSON and MP3 responses",),17)

node(1250,122,260,78,"Groq and Gemini","Passages and coaching")
node(1250,246,260,70,"Edge TTS","Reference speech")
arrow((963,132),(1120,132))
arrow((1120,148),(963,148))
text(1250,63,("Prompts and generated text",),17)
arrow((963,180),(1051,180),(1051,234),(1120,234))
arrow((1120,253),(1031,253),(1031,198),(963,198))
text(1227,298,("Text and voice / MP3",),18)

node(470,310,280,92,"Speech analysis","Measured features and rules","Exercise recommendations",size=19)
node(836,310,278,92,"Async video worker","Speech and visual features","Window fusion and scoring",size=19)
arrow((470,210),(470,264))
arrow((836,210),(836,264))
text(484,238,("Audio upload",),17,"start")
text(849,238,("Video job",),17,"start")
node(438,473,222,88,"Wav2Vec2 scorer","CPU inference","Optional fluency score",size=19)
node(657,473,178,88,"Shared media tools","FFmpeg and","local Whisper",size=19)
node(876,473,214,88,"Visual analysis","MediaPipe landmarks","and OpenCV",size=19)
arrow((438,356),(438,429))
arrow((565,356),(565,392),(620,392),(620,429))
arrow((741,356),(741,392),(694,392),(694,429))
arrow((876,356),(876,429))
node(875,569,212,54,"Video job cache",size=20)
arrow((975,310),(988,310),(988,556),(981,556))
arrow((981,579),(997,579),(997,329),(975,329))

node(438,730,236,74,"Local model artifacts","Checkpoint and scaler",size=19)
arrow((438,693),(438,517))
text(448,647,("Load weights and scales",),17,"start")
node(438,859,300,72,"Offline model training","Wav2Vec2 regression and validation",size=18)
arrow((438,823),(438,767))
text(451,797,("Write artifacts",),17,"start")
node(740,730,266,86,"MongoDB","Users, exercises and sessions")
node(1057,730,280,86,"Temporary media files","Uploads, WAV and video frames",size=19)
arrow((715,616),(715,687))
arrow((755,687),(755,616))

arrow((930,616),(930,640),(1034,640),(1034,687))
arrow((1076,687),(1076,627),(967,627),(967,616))
text(829,652,("Documents",),17)
text(1146,648,("Stage / read",),17)
svg.append("</svg>")
for directory in ("PNG","SVG"):
    (ROOT/directory).mkdir(parents=True,exist_ok=True)
(ROOT/"SVG"/f"{NAME}.svg").write_text("\n".join(svg),encoding="utf-8")
im.save(ROOT/"PNG"/f"{NAME}.png",dpi=(300,300))




