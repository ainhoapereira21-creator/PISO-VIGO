import numpy as np, subprocess, math
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
W,H,FPS=1080,1920,30
A='/home/user/PISO-VIGO/a-plus/'
FONT='/tmp/claude-0/s/924343288304/scratchpad/fonts/CG.ttf'
def font(sz,var='SemiBold'):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_name(var)
    except Exception as e: pass
    return f
ring=Image.open(A+'m1_raw.png').convert('RGB')
key=Image.open(A+'m2_raw.png').convert('RGB')
IVORY=(243,233,210); GOLD=(214,178,108)
def bg_from(img):
    b=img.copy(); r=max(W/b.width,H/b.height)
    b=b.resize((int(b.width*r)+2,int(b.height*r)+2),Image.LANCZOS)
    x=(b.width-W)//2; y=(b.height-H)//2
    b=b.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(40))
    return ImageEnhance.Brightness(b).enhance(0.35)
# shots: (source crop box function of t in [0,1]), duration, texts
def ease(t): return t*t*(3-2*t)
shots=[
 dict(src=ring, box=lambda t:(980,0,1620,640), zoom=(1.0,1.10), dur=3.2,
      text=[("Encuentras un anillo",0.15),("bajo el suelo de tu habitación…",0.45)]),
 dict(src=ring, box=lambda t:(1280,0,1920,640), zoom=(1.12,1.0), dur=3.2,
      text=[("…y un príncipe de 1815",0.1),("aparece en tu cuarto.",0.4)]),
 dict(src=key, box=lambda t:(int(512*ease(t)),0,int(512*ease(t))+1024,1024), zoom=(1.0,1.0), dur=3.4,
      text=[("Un chico de su siglo.",0.1),("Un príncipe de otro.",0.45)]),
 dict(src=key, box=lambda t:(800,288,1536,1024), zoom=(1.0,1.12), dur=3.4,
      text=[("Academia de élite",0.05),("Sociedad secreta",0.3),("Siete deseos con un precio",0.55)], gold=True),
]
FG=1000; FY=600  # foreground square size and top
XF=0.4  # crossfade seconds
def render_shot(s,t,local_sec):
    x0,y0,x1,y1=s['box'](t)
    crop=s['src'].crop((x0,y0,x1,y1))
    z=s['zoom'][0]+(s['zoom'][1]-s['zoom'][0])*ease(t)
    cw,ch=crop.size; nw,nh=cw/z,ch/z
    cx,cy=cw/2,ch/2
    crop=crop.crop((int(cx-nw/2),int(cy-nh/2),int(cx+nw/2),int(cy+nh/2))).resize((FG,FG),Image.LANCZOS)
    frame=s['bg'].copy()
    # soft edge mask
    m=Image.new('L',(FG,FG),0); d=ImageDraw.Draw(m); d.rectangle((24,24,FG-24,FG-24),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(22))
    frame.paste(crop,((W-FG)//2,FY),m)
    d=ImageDraw.Draw(frame,'RGBA')
    f=font(66 if not s.get('gold') else 62)
    lines=s['text']; y=300 if not s.get('gold') else 260
    for txt,appear in lines:
        a=max(0,min(1,(local_sec-appear*s['dur'])/0.35))
        if a>0:
            col=GOLD if s.get('gold') else IVORY
            tw=d.textlength(txt,font=f)
            for dx,dy in ((0,3),(2,3)):
                d.text(((W-tw)/2+dx,y+dy),txt,font=f,fill=(0,0,0,int(160*a)))
            d.text(((W-tw)/2,y),txt,font=f,fill=col+(int(255*a),))
        y+=88 if not s.get('gold') else 82
    return frame
for s in shots: s['bg']=bg_from(s['src'].crop(s['box'](0)))
endbg=ImageEnhance.Brightness(bg_from(ring.crop((980,0,1620,640)))).enhance(0.8)
def end_card(sec):
    fr=endbg.copy(); d=ImageDraw.Draw(fr,'RGBA')
    items=[("Bellcroft Academy",font(110,'Bold'),IVORY,760,0.0),
           ("El umbral del anillo",font(72,'Medium'),GOLD,900,0.35),
           ("Libro I",font(56,'Medium'),IVORY,1000,0.6),
           ("Enlace en el perfil",font(52,'Medium'),IVORY,1180,1.0)]
    for txt,f,col,y,ap in items:
        a=max(0,min(1,(sec-ap)/0.5))
        if a>0:
            tw=d.textlength(txt,font=f)
            d.text(((W-tw)/2+2,y+3),txt,font=f,fill=(0,0,0,int(170*a)))
            d.text(((W-tw)/2,y),txt,font=f,fill=col+(int(255*a),))
    # thin gold rule
    
    return fr
END=3.0
total=sum(s['dur'] for s in shots)+END
N=int(total*FPS)
rng=np.random.default_rng(1)
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.45*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2; vig=np.clip(vig,0.55,1)[...,None]
p=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',
  '/home/user/PISO-VIGO/a-plus/reel_bellcroft_1080x1920.mp4'],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
starts=[];acc=0
for s in shots: starts.append(acc); acc+=s['dur']
def frame_at(sec):
    for i,s in enumerate(shots):
        if starts[i]<=sec<starts[i]+s['dur']:
            return render_shot(s,(sec-starts[i])/s['dur'],sec-starts[i]),i
    return end_card(sec-acc),len(shots)
for n in range(N):
    sec=n/FPS
    fr,i=frame_at(sec)
    # crossfade into next segment
    nxt_start=(starts[i]+shots[i]['dur']) if i<len(shots) else None
    if nxt_start and sec>nxt_start-XF:
        fr2,_=frame_at(nxt_start+0.001)
        fr=Image.blend(fr,fr2,(sec-(nxt_start-XF))/XF)
    if sec<0.4: fr=ImageEnhance.Brightness(fr).enhance(sec/0.4)
    if sec>total-0.6: fr=ImageEnhance.Brightness(fr).enhance(max(0,(total-sec)/0.6))
    a=np.asarray(fr,dtype=np.float32)*vig
    a+=rng.normal(0,3.5,(H,W,1)).astype(np.float32)
    p.stdin.write(np.clip(a,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('frames',N,'secs',total)
