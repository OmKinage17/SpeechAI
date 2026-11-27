
"""Render Figure 4.7 as SVG and a 300 dpi, A4-width PNG.

Run with Python and Pillow from any directory. Node text and edge coordinates
below are the editable diagram definition. Times New Roman is used for PNG
rendering when installed on Windows. Liberation Serif is also supported.
"""
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
NAME = "Figure_4_7_Class"
WIDTH, HEIGHT = 1280, 1160
SCALE = 2.25
FONT = next(path for path in (
    Path("C:/Windows/Fonts/times.ttf"),
    Path("/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf"),
) if path.is_file())
im = Image.new("RGB", (round(WIDTH*SCALE), round(HEIGHT*SCALE)), "white")
draw = ImageDraw.Draw(im)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="9.6in" height="8.7in" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
    '<title id="title">Figure 4.7. SpeechAI Class Diagram</title>',
    '<desc id="desc">Core Python classes for speech scoring and typed API data models.</desc>',
    '<rect width="1280" height="1160" fill="white"/>',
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

def line(*points):
    coords=" ".join(f"{x},{y}" for x,y in points)
    svg.append(f'<polyline points="{coords}" fill="none" stroke="black" stroke-width="1.6"/>')
    draw.line(scaled(points),fill="black",width=round(1.6*SCALE))

def klass(x,y,w,name,fields,methods=(),base=None):
    left=x-w/2
    header=56 if base else 34
    end=y+header+len(fields)*23+10
    bottom=end+(len(methods)*23+10 if methods else 0)
    svg.append(f'<rect x="{left}" y="{y}" width="{w}" height="{bottom-y}" fill="white" stroke="black" stroke-width="1.6"/>')
    draw.rectangle(scaled([(left,y),(left+w,bottom)]),fill="white",outline="black",width=round(1.6*SCALE))
    text(x,y+17,[name],21)
    if base:
        text(x,y+40,[f"extends {base}"],16)
    line((left,y+header),(left+w,y+header))
    for i,field in enumerate(fields):
        text(left+9,y+header+16+i*23,[field],17,"start")
    if methods:
        line((left,end),(left+w,end))
        for i,method in enumerate(methods):
            text(left+9,end+16+i*23,[method],17,"start")
    return bottom

def diamond(x,y):
    points=[(x,y),(x-5,y+8),(x,y+16),(x+5,y+8)]
    coords=" ".join(f"{a},{b}" for a,b in points)
    svg.append(f'<polygon points="{coords}" fill="black"/>')
    draw.polygon(scaled(points),fill="black")

text(640,22,["Speech scoring and inference"],24)
scorer=klass(206,56,342,"Wav2Vec2SpeechScorer",
    ["backbone: Wav2Vec2Model","config: ScorerConfig","regression_head: nn.Sequential"],
    ["forward(input_values, attention_mask)","compute_loss(predictions, targets, weights)","freeze_backbone(freeze)","freeze_feature_extractor()"],"nn.Module")
infer=klass(640,56,284,"SpeechScorerInference",
    ["device: torch.device","config: ScorerConfig"],
    ["preprocess_audio(audio_path)","predict(audio_path)","generate_feedback(metrics)"])
scaler=klass(1074,56,326,"ParameterScaler",
    ["parameter_names: list","means, stds, mins, maxs: dict","fitted: bool"],
    ["fit(df)","transform(targets)","inverse_transform(normalized_targets)","save(filepath), load(filepath)"])
line((377,143),(498,143))
text(437,126,["model [1]"],17)
line((782,143),(911,143))
text(846,126,["scaler [1]"],17)
klass(206,382,342,"AttentivePooling",["attention: nn.Sequential"],["forward(hidden_states, attention_mask)"],"nn.Module")
klass(640,382,284,"ScorerConfig",["backbone_name: str","sample_rate: int","max_audio_length_seconds: float","num_parameters: int","hidden_dim: int"])
klass(1074,382,326,"SpeechScoringDataset",["is_training: bool","data_root_dir: str"],["load_audio(audio_rel_path)","__len__(), __getitem__(idx)"],"Dataset")
line((206,scorer),(206,382))
diamond(206,scorer)
text(267,353,["pooling [1]"],17)
line((640,infer),(640,382))
text(686,325,["config [1]"],17)
line((345,scorer),(345,349),(587,349),(587,382))
text(455,334,["config [1]"],17)
line((782,455),(911,455))
text(847,440,["config [1]"],17)
line((1074,scaler),(1074,382))
text(1123,353,["scaler [1]"],17)

text(640,608,["API request and response models"],24)
klass(172,650,275,"RegisterRequest",["name, email, password: str"],base="BaseModel")
klass(172,766,275,"LoginRequest",["email, password: str"],base="BaseModel")
parent=klass(640,650,390,"VideoSessionDetail",
    ["id, user_id, status, stage: str","task_type: str; duration_sec: float","quality_warnings: list; timings: dict"],base="BaseModel")
klass(1101,650,285,"VideoJobResponse",
    ["job_id, status, stage: str","created_at: str; error: str [0..1]"],base="BaseModel")
line((640,parent),(640,865))
diamond(640,parent)
xs=[135,388,640,892,1145]
line((xs[0],865),(xs[-1],865))
children=[
 ("SpeechFeatures","speech [0..1]",["transcript: str","word_count: int; wpm: float","filler_count: int","repetition_count: int","long_pauses: int"]),
 ("VisualFeatures","visual [0..1]",["face_presence_ratio: float","camera_facing_ratio: float","head_motion: float","posture_ok_ratio: float [0..1]"]),
 ("WindowTimelineItem","timeline [0..*]",["t_start, t_end: float","wpm, pause_ratio: float","filler_count: int","flags: list"]),
 ("ScoresBreakdown","scores [0..1]",["overall_100, overall_10: float","weights_used: dict","unavailable: list"]),
 ("FeedbackItem","feedback [0..*]",["category: str","severity: str","message: str"])]
for x,(name,role,fields) in zip(xs,children):
    line((x,865),(x,916))
    text(x+9,891,[role],16,"start")
    klass(x,916,239,name,fields,base="BaseModel")
text(640,1136,["Selected attributes and operations. Brackets indicate multiplicity."],17)
svg.append("</svg>")
for directory in ("PNG","SVG"):
    (ROOT/directory).mkdir(parents=True,exist_ok=True)
(ROOT/"SVG"/f"{NAME}.svg").write_text("\n".join(svg),encoding="utf-8")
im.save(ROOT/"PNG"/f"{NAME}.png",dpi=(300,300))




