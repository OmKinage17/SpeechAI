
"""Render Figure 1.1 as SVG and a 300 dpi, A4-width PNG.

Run with Python and Pillow from any directory. Node text and edge coordinates
below are the editable diagram definition. Times New Roman is used for PNG
rendering when installed on Windows. Liberation Serif is also supported.
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAME = "Figure_1_1_Processing_Workflow"
WIDTH, HEIGHT = 1050, 1470
SCALE = 2.4
FONT = next(path for path in (
    Path("C:/Windows/Fonts/times.ttf"),
    Path("/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"),
) if path.is_file())
im = Image.new("RGB", (round(WIDTH*SCALE), round(HEIGHT*SCALE)), "white")
draw = ImageDraw.Draw(im)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="8.4in" height="11.76in" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
    '<title id="title">Figure 1.1. SpeechAI Processing Workflow</title>',
    '<desc id="desc">SpeechAI branches into synchronous audio analysis and asynchronous video analysis. Session reports draw from saved history.</desc>',
    '<rect width="1050" height="1470" fill="white"/>',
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

L,R=230,820
# Route the two task branches and the main downward paths.
arrow((525,85),(525,111))
arrow((410,151),(L,151),(L,209))
arrow((640,151),(R,151),(R,209))
text(312,136,("Audio practice",),18)
text(735,136,("Video presentation",),18)

for x,pairs in (
    (L,[(281,310),(382,411),(483,512),(584,613),(685,715),(819,862),(934,966),(1038,1070)]),
    (R,[(281,310),(382,411),(483,512),(584,613),(685,715),(787,819),(891,922),(1022,1070)]),
):
    for a,b in pairs:
        arrow((x,a),(x,b))
text(244,397,("Audio and optional target",),17,"start")
text(833,397,("Queued job",),17,"start")
arrow((640,346),(621,346),(621,855),(640,855))
text(608,810,("Job ID",),17,"end")
text(833,909,("Status and payload",),17,"start")

# Both score outcomes join before coaching. Failures terminate in their lane.
arrow((376,767),(418,767),(418,898),(410,898))
text(395,747,("No",),17)
text(424,821,("Use rule", "score"),17,"start")
text(245,839,("Use model score",),17,"start")
arrow((410,447),(480,447),(480,535))
text(444,432,("Error",),17)
arrow((410,548),(452,548))
arrow((669,972),(588,972))
text(629,953,("Failed",),17)
text(834,1045,("Completed",),17,"start")

# Separate history reads from the synchronous result and the polling response.
arrow((50,1002),(30,1002),(30,1268),(350,1268))
arrow((1000,751),(1020,751),(1020,1268),(700,1268))
text(201,1252,("Saved audio sessions",),17)
text(847,1252,("Saved video sessions",),17)
arrow((L,1142),(L,1189),(415,1189),(415,1232),dashed=True)
arrow((R,1142),(R,1189),(635,1189),(635,1232),dashed=True)
text(318,1174,("Open history",),17)
text(730,1174,("Open history",),17)
arrow((525,1304),(525,1352))
text(540,1328,("Session history",),17,"start")

node(525,53,384,64,"Learner opens SpeechAI")
node(525,151,230,80,"Choose task",diamond=True)
node(L,245,360,72,"Free speech or guided practice","Optional passage and reference TTS")
node(L,346,360,72,"Record microphone audio","Submit for synchronous analysis")
node(L,447,360,72,"Convert to mono WAV with FFmpeg","Transcribe with local Whisper")
node(L,548,360,72,"Measure pace, fillers, stammers,","pauses, clarity and optional WER")
node(L,649,360,72,"Calculate rule score and match drills","Attempt local Wav2Vec2 inference")
node(L,767,292,104,"Finite local","model score?",diamond=True)
node(L,898,360,72,"Resolve coaching text","Local model, Gemini, Groq or rules")
node(L,1002,360,72,"Update streak and attempt to save","audio session to MongoDB")
node(L,1106,360,72,"Show speech scores, feedback","and recording playback")

node(R,245,360,72,"Set presentation task context","Record camera and microphone")
node(R,346,360,72,"Upload video and queue analysis","Return HTTP 202 and job ID")
node(R,447,360,72,"Worker extracts audio and","samples video frames with FFmpeg")
node(R,548,360,72,"Whisper speech features and","MediaPipe / OpenCV visual features")
node(R,649,360,72,"Fuse 5-second windows; score available","dimensions; add rule / Gemini coaching",size=19)
node(R,751,360,72,"Update job cache and attempt to save","video status or report to MongoDB")
node(R,855,360,72,"Browser polls job ID","API reads cache, then MongoDB")
node(R,972,302,100,"Terminal","job status?",diamond=True)
node(R,1106,360,72,"Show video scores, feedback","and presentation timeline")

node(525,570,146,70,"Analysis failed","HTTP error; retry",size=17)
node(513,972,150,60,"Show error","Allow retry",size=17)
arrow((971,972),(1009,972),(1009,855),(1000,855))
text(991,944,("Pending",),16,"end")
node(525,1268,350,72,"Read saved session history","and calculate progress")
node(525,1388,352,72,"Show progress dashboard","and previous session reports")

svg.append("</svg>")
for directory in ("PNG","SVG"):
    (ROOT/directory).mkdir(parents=True,exist_ok=True)
(ROOT/"SVG"/f"{NAME}.svg").write_text("\n".join(svg),encoding="utf-8")
im.save(ROOT/"PNG"/f"{NAME}.png",dpi=(300,300))


