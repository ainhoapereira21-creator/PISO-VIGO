import numpy as np, subprocess, math, sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
W,H,FPS=1080,1920,30
SRC=Image.open('/root/.claude/uploads/1370e8a3-1a9f-5183-95ec-1cf8f3c92b58/0d005301-image.png').convert('RGB')
SW,SH=SRC.size
base=np.asarray(SRC,dtype=np.float32)
FONT='/tmp/claude-0/s/924343288304/scratchpad/fonts/CG.ttf'
def font(sz,var='SemiBold'):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_name(var)
    except Exception: pass
    return f
IVORY=(246,236,214); GOLD=(222,186,112)
yy,xx=np.mgrid[0:SH,0:SW].astype(np.float32)
def glow(cx,cy,r): return np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*r*r)))[...,None]
G1=glow(873,560,110); G2=glow(925,790,55); G3=glow(170,50,100)
WARM=np.array([1.0,0.72,0.38],dtype=np.float32)
def fl(t,s): return 0.55*math.sin(t*9.1+s)+0.3*math.sin(t*23.7+s*2)+0.15*math.sin(t*47.3+s*3)
_cache={}
def src_at(t):
    k=round(t*FPS)
    if k in _cache: return _cache[k]
    a=base+55*WARM*(G1*(0.6+0.4*fl(t,0.3))+G2*(0.6+0.4*fl(t,1.7))+G3*(0.5+0.5*fl(t,4.1))*0.6)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); _cache.clear(); _cache[k]=im; return im
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def L(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(4))
# background: blurred darkened full image
BG=ImageEnhance.Brightness(SRC.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(38))).enhance(0.28)
# shots: crop boxes (x0,y0,x1,y1) start->end, inset size (w,h), inset top y, text
shots=[
 dict(dur=3.6, a=(150,262,830,1112), b=(178,297,802,1077), iw=872, ih=1090, iy=650,
      text=["Una academia de élite.","Una sociedad secreta."]),
 dict(dur=3.5, a=(360,1095,941,1461), b=(300,1070,941,1474), iw=1000, ih=630, iy=820,
      text=["Un chico que lo tiene todo.","Y otro que llega del pasado."]),
 dict(dur=3.5, a=(0,1080,700,1521), b=(50,1110,650,1488), iw=1000, ih=630, iy=820,
      text=["Siete deseos.","Y un precio que pagará otro."]),
 dict(dur=4.4, a=(0,240,941,1090), b=(30,270,911,1066), iw=1000, ih=903, iy=760,
      lst=["Dark academia","Sectas y secretos","Triángulo amoroso","Siete deseos","Un secreto que rompe el tiempo"]),
 dict(dur=5.6, full=True),
]
XF=0.5
starts=[];acc=0
for s in shots: starts.append(acc); acc+=s['dur']
TOTAL=acc
def draw_lines(d,lines,y0,f,col,ls,step,delay0,gap):
    y=y0
    for i,line in enumerate(lines):
        a=1.0 if delay0<0 else ease((ls-delay0-i*gap)/0.5); off=int(16*(1-a))
        if a>0:
            tw=d.textlength(line,font=f); x=(W-tw)/2
            d.text((x+2,y+off+3),line,font=f,fill=(0,0,0,int(150*a)))
            d.text((x,y+off),line,font=f,fill=col+(int(255*a),))
        y+=step
def inset_frame(s,ls,t,sec):
    fr=BG.copy()
    box=L(s['a'],s['b'],ease(t))
    c=src_at(sec).crop(tuple(int(v) for v in box)).resize((s['iw'],s['ih']),Image.LANCZOS)
    c=c.filter(ImageFilter.UnsharpMask(radius=1.6,percent=45,threshold=2))
    x=(W-s['iw'])//2; y=s['iy']
    # drop shadow
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle((x+6,y+14,x+s['iw']+6,y+s['ih']+14),fill=200)
    sh=sh.filter(ImageFilter.GaussianBlur(24)); fr.paste((0,0,0),(0,0),sh)
    fr.paste(c,(x,y))
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((x-10,y-10,x+s['iw']+9,y+s['ih']+9),outline=GOLD+(150,),width=2)
    # small ornament under text zone
    first=s is shots[0]
    if s.get('text'):
        draw_lines(d,s['text'],330 if s['ih']>1000 else 420,font(70),IVORY,ls,94,-1 if first else 0.2,0.4)
        if first and ls<0.05: pass
    if s.get('lst'):
        draw_lines(d,s['lst'],235,font(58,'Medium'),GOLD,ls,82,0.15,0.5)
    return fr
def full_frame(s,ls,t,sec):
    z=1.0+0.07*ease(t)
    w,h=SW/z,SH/z; x0=(SW-w)/2; y0=(SH-h)/2-15*ease(t)
    fr=src_at(sec).crop((int(x0),int(max(y0,0)),int(x0+w),int(max(y0,0)+h))).resize((W,H),Image.LANCZOS)
    fr=fr.filter(ImageFilter.UnsharpMask(radius=1.6,percent=40,threshold=2))
    k=ease((ls-2.0)/0.8)
    if k>0:
        dim=ImageEnhance.Brightness(fr.filter(ImageFilter.GaussianBlur(6))).enhance(0.32)
        fr=Image.blend(fr,dim,k)
        d=ImageDraw.Draw(fr,'RGBA')
        items=[("Adéntrate en el mundo",font(64,'Medium'),IVORY,700),
               ("Bellcroft",font(150,'Bold'),IVORY,780),
               ("Ya disponible · Novela 2026",font(54,'Medium'),GOLD,990),
               ("La saga de la que se hablará en 2027",font(48,'Medium'),IVORY,1070),
               ("Enlace en el perfil",font(46,'SemiBold'),GOLD,1190)]
        for j,(txt,f,col,y) in enumerate(items):
            a=ease((ls-2.4-j*0.35)/0.55); off=int(14*(1-a))
            if a>0:
                tw=d.textlength(txt,font=f); x=(W-tw)/2
                d.text((x+2,y+off+3),txt,font=f,fill=(0,0,0,int(160*a)))
                d.text((x,y+off),txt,font=f,fill=col+(int(255*a),))
        a=ease((ls-3.0)/0.6); d.line((440,965,640,965),fill=GOLD+(int(170*a),),width=2)
    return fr
def frame_for(i,ls,sec):
    s=shots[i]; t=ls/s['dur']
    return full_frame(s,ls,t,sec) if s.get('full') else inset_frame(s,ls,t,sec)
rng=np.random.default_rng(7); NP=50
P=dict(x=rng.uniform(0,W,NP),y=rng.uniform(0,H,NP),vy=rng.uniform(-38,-10,NP),vx=rng.uniform(-7,7,NP),r=rng.uniform(1.4,4.0,NP),ph=rng.uniform(0,6.28,NP))
gy,gx=np.mgrid[0:H,0:W]; vig=np.clip(1-0.42*(((gx-W/2)/(W/2))**2+((gy-H/2)/(H/2))**2)/2,0.6,1).astype(np.float32)[...,None]
def particles(fr,sec):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for k in range(NP):
        x=(P['x'][k]+P['vx'][k]*sec+12*math.sin(sec*0.8+P['ph'][k]))%W
        y=(P['y'][k]+P['vy'][k]*sec)%H
        a=int(95+70*math.sin(sec*2+P['ph'][k])); r=P['r'][k]
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,214,150,max(0,a)))
    lay=lay.filter(ImageFilter.GaussianBlur(1.6))
    fr=fr.convert('RGBA'); fr.alpha_composite(lay); return fr.convert('RGB')
grain=np.random.default_rng(3)
def render(sec):
    i=max(j for j in range(len(shots)) if starts[j]<=sec)
    fr=frame_for(i,sec-starts[i],sec)
    e=starts[i]+shots[i]['dur']
    if i<len(shots)-1 and sec>e-XF:
        fr=Image.blend(fr,frame_for(i+1,0.0,sec),ease((sec-(e-XF))/XF))
    fr=particles(fr,sec)
    if sec>TOTAL-0.6: fr=ImageEnhance.Brightness(fr).enhance(max(0,(TOTAL-sec)/0.6))
    a=np.asarray(fr,dtype=np.float32)*vig+grain.normal(0,2.5,(H,W,1)).astype(np.float32)
    return np.clip(a,0,255).astype(np.uint8)
if len(sys.argv)>1:  # preview stills
    for t in map(float,sys.argv[1:]): Image.fromarray(render(t)).save(f'/tmp/claude-0/s/924343288304/scratchpad/reel2/p_{t}.jpg',quality=90)
    sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-f','lavfi','-i','anullsrc=channel_layout=stereo:sample_rate=48000',
  '-c:v','libx264','-preset','slow','-crf','19','-profile:v','high','-pix_fmt','yuv420p',
  '-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',
  '/home/user/PISO-VIGO/a-plus/reel_comercial_bellcroft_1080x1920.mp4'],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for n in range(int(TOTAL*FPS)):
    p.stdin.write(render(n/FPS).tobytes())
p.stdin.close(); p.wait(); print('secs',TOTAL)
