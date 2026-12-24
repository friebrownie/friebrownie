"""Portable Pillow-only animation fallback for GitHub's SVG image renderer."""
import math
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont, ImageColor
from generate_cards import ASSETS, BLUE, CYAN, WHITE, MUTED
NS='{http://www.w3.org/2000/svg}'

def font(size,bold=False):
    choices=['DejaVuSansMono-Bold.ttf' if bold else 'DejaVuSansMono.ttf', 'consolab.ttf' if bold else 'consola.ttf', 'courbd.ttf' if bold else 'cour.ttf']
    for name in choices:
        try: return ImageFont.truetype(name,int(size))
        except OSError: pass
    return ImageFont.load_default(size=int(size))

def simple_svg(name):
    root=ET.parse(ASSETS/name).getroot(); image=Image.new('RGB',(int(root.get('width')),int(root.get('height'))),'#080F1C'); d=ImageDraw.Draw(image)
    for el in root:
        kind=el.tag.split('}')[-1]
        if kind=='rect':
            x,y,w,h=[float(el.get(a,0)) for a in ('x','y','width','height')]; fill=el.get('fill'); stroke=el.get('stroke'); radius=float(el.get('rx',0)); box=(x,y,x+w-1,y+h-1)
            if w<1 or h<1: continue
            d.rounded_rectangle(box,radius=max(0,min(radius,w/2,h/2)),fill=None if fill=='none' else fill,outline=stroke,width=int(float(el.get('stroke-width',1))))
        elif kind=='text':
            x,y=float(el.get('x')),float(el.get('y')); f=font(float(el.get('font-size',14)),el.get('font-weight')=='bold'); anchor={'start':'ls','middle':'ms','end':'rs'}.get(el.get('text-anchor'),'ls'); d.text((x,y),el.text or '',font=f,fill=el.get('fill',WHITE),anchor=anchor)
    return image,root

def save(frames,name,duration):
    frames[0].save(ASSETS/name,save_all=True,append_images=frames[1:],duration=duration,loop=0,optimize=True,disposal=1)

def header_gif():
    base,root=simple_svg('header.svg'); pixels=[]
    for el in root.iter(NS+'rect'):
        if el.get('width')=='9' and el.get('height')=='9' and 96<=float(el.get('y'))<=162 and float(el.get('x'))>=222:
            pixels.append((float(el.get('x')),float(el.get('y')),el.get('fill')))
    frames=[]
    for i in range(42):
        img=base.copy(); d=ImageDraw.Draw(img); sweep=150+i*22
        for x,y,c in pixels:
            a=max(0,1-abs(x-sweep)/85)*.8
            if a:
                rgb=ImageColor.getrgb(c); light=ImageColor.getrgb('#E0F2FE'); mixed=tuple(round(v+(l-v)*a) for v,l in zip(rgb,light)); d.rounded_rectangle((x,y,x+8,y+8),radius=1,fill=mixed)
        frames.append(img)
    save(frames,'animated-header.gif',125)

def ocean_gif():
    base,_=simple_svg('pixel-ocean.svg'); frames=[]
    for i in range(32):
        img=base.copy(); d=ImageDraw.Draw(img); t=i/32*2*math.pi
        d.rounded_rectangle((25,155,974,219),radius=6,fill='#103B60')
        for row in range(3):
            for j in range(30):
                x=30+j*31; y=159+row*19+round(4*math.sin(j*.6+row+t)); d.rectangle((x,y,x+21,y+4),fill=[CYAN,BLUE,'#155D91'][row])
        dx=round(14*math.sin(t)); dy=round(4*math.sin(t*2));
        def box(x,y,w,h,c): d.rectangle((x+dx,y+dy,x+dx+w-1,y+dy+h-1),fill=c)
        box(460,145,80,9,CYAN); box(470,154,60,9,'#2563EB'); box(480,163,40,6,'#155D91'); box(498,103,4,42,WHITE)
        d.polygon([(496+dx,106+dy),(496+dx,140+dy),(465+dx,140+dy)],fill='#BAE6FD'); d.polygon([(505+dx,110+dy),(535+dx,140+dy),(505+dx,140+dy)],fill=BLUE)
        frames.append(img)
    save(frames,'pixel-ocean.gif',180)

def snake_gif():
    base,_=simple_svg('contribution-snake.svg'); root=ET.parse(ASSETS/'contributions.svg').getroot(); cells={}
    for r in root.iter(NS+'rect'):
        if r.get('width')=='13' and r.get('height')=='13':
            c=(int(r.get('x'))-65)//16; row=(int(r.get('y'))-110)//16
            if 0<=c<54 and 0<=row<7: cells[c,row]=r.get('fill')
    if not cells: save([base],'contribution-snake.gif',1000); return
    route=[(c,r) for c in range(max(c for c,r in cells)+1) for r in (range(7) if c%2==0 else range(6,-1,-1)) if (c,r) in cells]
    frames=[]; visited=set()
    # Two cells per frame keeps the animation lightweight.
    for i in range(0,len(route),2):
        visited.update(route[max(0,i-1):i+1]); img=base.copy(); d=ImageDraw.Draw(img)
        for c,r in visited:
            if cells[c,r]!='#101E30':
                x,y=65+c*16,105+r*16; d.rounded_rectangle((x,y,x+12,y+12),radius=2,fill='#101E30')
        for j in range(min(i,5),-1,-1):
            c,r=route[i-j]; x,y=65+c*16,105+r*16; d.rounded_rectangle((x,y,x+12,y+12),radius=2,fill=['#E0F2FE',CYAN,BLUE,'#1688BD','#155D91','#103B60'][j])
        frames.append(img)
    save(frames,'contribution-snake.gif',130)

def generate_gifs():
    header_gif(); ocean_gif(); snake_gif()

if __name__=='__main__': generate_gifs()
