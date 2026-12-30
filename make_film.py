"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
two 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==16
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    n=min(n,int(n*(540 if x==910 else 1140)/max(1,face(k,n).getlength(s))));f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="Two logs almost in step"
code="JSP-000021"
credits="Exact log identities   •   Schanuel implication stated conditionally"
screen=[["Two logs almost in step","Two prime coordinates","Powers of 2 and 3","A question about independence"],["Factor an integer","12 = 2² × 3","Vector (2, 1)","The coordinates are exponents"],["Reverse the counts","18 = 2 × 3²","Vector (1, 2)","The two arrows span a plane"],["Now take logarithms","x = log 2      y = log 3","log 12 = 2x + y","Multiplication becomes addition"],["Start another sequence","3, 18, 108, …","Multiply by 6","Use adjacent terms"],["Exponent vectors","Index k starts at zero","u = (k, k+1)","v = (k+1, k+2)"],["Almost parallel","Their difference is fixed","v − u = (1, 1)","The angle shrinks"],["Signed area","k(k+2) − (k+1)²","Always −1","Never zero"],["The inverse","Logs of adjacent terms U and V","x = (k+1)V − (k+2)U","y = (k+1)U − kV"],["A linear relation?","Clear denominators and exponentiate","2ᴬ 3ᴮ = 1","Unique factorization forces A = B = 0"],["What about products of logs?","A different test","P(U,V) = 0 ?","A polynomial can have higher degree"],["Schanuel’s statement","Two rationally independent arguments","trdeg ≥ 2","Count the arguments and their exponentials"],["Exponentials here","eᵁ and eⱽ are positive integers","They add zero transcendence","Use the real natural logarithm"],["Conditional conclusion","Two numbers carry the entire bound","U, V algebraically independent","Assuming Schanuel"],["The control experiment","4 and 8","3 log 4 = 2 log 8","The exponent vectors are parallel"],["Your experiment","Vary k and perturb the measurements","Exact determinant −1","Rounding can still destroy the inverse"]]
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/6)
    if i>=16:
        txt(640,185,title,50,ice,'t')
        txt(640,286,'Yuqi Meng    /    '+code+'    /    Exposition v1.0.0',30,mint,'b')
        txt(640,389,credits,25)
        txt(640,440,'ChatGPT generated the lesson and code. Synthetic narration.',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Lesson.lean',28,gold)
        return im
    txt(63,46,code+'    /    '+title.upper(),20,mint,'b','lm')
    txt(1215,46,f'{i+1:02}  /  16',20,mist,'b','rm')
    txt(63,109,screen[i][0],47,ice,'t','lm')
    line(63,156,1217,156)
    def dot(x,y,c,r=7):D.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def card():
        a,b,c=screen[i][1:]
        txt(640,238,a,32,mist);txt(640,353,b,43,gold);txt(640,475,c,28,mint,'b')
    def side():
        a,b,c=screen[i][1:]
        txt(910,254,a,29,mist);txt(910,358,b,35,gold);txt(910,467,c,25,mint,'b')
    if i<8 or i==14:
        ox,oy=165,520
        if i==14:K=[(2,0),(3,0)]
        elif i in [1,2]:K=[(2,1),(1,2)]
        else:
            k=int(11*v) if i in [0,5,6,7] else 0
            K=[(k,k+1),(k+1,k+2)]
        sc=302/max(max(x) for x in K)
        for j in range(1+int(302/sc)):
            line(ox+j*sc,193,ox+j*sc,oy);line(ox,oy-j*sc,512,oy-j*sc)
        for (a,b),col in zip(K,[mint,gold]):
            x=ox+sc*a;y=oy-sc*b
            line(ox,oy,x,y,col,4);dot(x,y,col,7)
        txt(337,556,'   and   '.join(str(x) for x in K),23,mist);side()
    else:card()
    line(63,595,1217,595);line(63,595,63+1154*t/112,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(17):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1,apad=whole_dur=119[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','119','Film.mp4'],stdin=sp.PIPE)
for i in range(119*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
