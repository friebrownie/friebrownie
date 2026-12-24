"""Self-contained SVG animations, with a static initial frame."""
import re
import math
import xml.etree.ElementTree as ET
from generate_cards import ASSETS, card_base, rect, text, save_svg, BLUE, CYAN, WHITE, MUTED, BORDER, CARD

NS = '{http://www.w3.org/2000/svg}'

def generate_animated_header():
    source = (ASSETS / 'header.svg').read_text(encoding='utf-8')
    # Highlight only the existing 5x7 title pixels, not the avatar.
    def glow(match):
        tag = match.group(0)
        x = float(match.group(1))
        delay = round((x-222)/720*3, 2)
        fill = re.search(r'fill="([^"]+)"', tag).group(1)
        return tag[:-2] + f'><animate attributeName="fill" values="{fill};{fill};#E0F2FE;{fill};{fill}" keyTimes="0;0.35;0.43;0.55;1" dur="7s" begin="{delay}s" repeatCount="indefinite"/></rect>'
    source = re.sub(r'<rect x="(\d+(?:\.\d+)?)" y="(?:96|107|118|129|140|151|162)" width="9" height="9"[^>]*?/>', glow, source)
    source = source.replace('01 // BLUE OCEAN', '01 // BLUE OCEAN V2').replace('SYSTEM ONLINE</text>', 'SYSTEM ONLINE<animate attributeName="opacity" values="1;0.5;1" dur="4s" repeatCount="indefinite"/></text>')
    (ASSETS / 'animated-header.svg').write_text(source, encoding='utf-8')


def generate_ocean():
    e = card_base(260, '17 // GRAND LINE', 'Keep sailing')
    e += [rect(25, 90, 950, 130, '#0A213B', 8), rect(25, 155, 950, 65, '#103B60', 6)]
    for row in range(3):
        for i in range(30):
            x = 30+i*31
            y = 159+row*19+round(4*math.sin(i*.6+row))
            e.append(f'<rect x="{x}" y="{y}" width="22" height="5" rx="1" fill="{[CYAN,BLUE,"#155D91"][row]}" opacity="0.65"><animate attributeName="opacity" values="0.35;0.9;0.35" begin="{i*.1:.1f}s" dur="3s" repeatCount="indefinite"/></rect>')
    # A tiny pixel sailboat, with gentle bobbing motion.
    e.append('<g><animateTransform attributeName="transform" type="translate" values="0 0;10 -4;20 0;10 4;0 0" dur="6s" repeatCount="indefinite"/>')
    e.extend([rect(460, 145, 80, 9, '#38BDF8'),rect(470,154,60,9,'#2563EB'),rect(480,163,40,6,'#155D91'),rect(498,103,4,42,WHITE),'<path d="M496 106 L496 140 L465 140 Z" fill="#BAE6FD"/>','<path d="M505 110 L535 140 H505 Z" fill="#00B4FF"/>','</g>'])
    e.append(text(500,244,'the grand line is just another roadmap.',14,MUTED,anchor='middle'))
    save_svg('pixel-ocean.svg',1000,260,e)


def generate_snake():
    # Read the actual rendered calendar, including an offline snapshot if available.
    root = ET.parse(ASSETS / 'contributions.svg').getroot()
    cells = {}
    for r in root.iter(NS+'rect'):
        if r.get('width') == '13' and r.get('height') == '13':
            col=(int(r.get('x'))-65)//16; row=(int(r.get('y'))-110)//16
            if 0 <= col < 54 and 0 <= row < 7:
                cells[col,row]=r.get('fill')
    e=card_base(245,'08 // PIXEL SNAKE','Contribution snake')
    if not cells:
        e.append(text(500,150,'Calendar unavailable.',20,MUTED,anchor='middle'))
    else:
        # Serpentine route; each cell is visited exactly once in a loop.
        cols=max(c for c,r in cells)+1
        route=[(c,r) for c in range(cols) for r in (range(7) if c%2==0 else range(6,-1,-1)) if (c,r) in cells]
        n=len(route); duration=24
        def pos(p): return 65+p[0]*16,105+p[1]*16
        for idx,p in enumerate(route):
            x,y=pos(p); color=cells[p]
            if color != '#101E30':
                t=idx/n
                # Remove visited active cells until the loop resets.
                e.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="2" fill="{color}"><animate attributeName="fill" values="{color};#101E30;#101E30" keyTimes="0;{max(0.0001,t):.6f};1" calcMode="discrete" dur="{duration}s" repeatCount="indefinite"/></rect>')
            else: e.append(rect(x,y,13,13,color,2))
        # Animate discrete body segments along the same grid route.
        for offset in range(5,-1,-1):
            coords=[pos(route[max(0,i-offset)]) for i in range(n)]
            values=';'.join(f'{x} {y}' for x,y in coords)
            x,y=coords[0]
            e.append(f'<g transform="translate({x} {y})"><animateTransform attributeName="transform" type="translate" values="{values}" calcMode="discrete" dur="{duration}s" repeatCount="indefinite"/>{rect(0,0,13,13,"#E0F2FE" if offset==0 else BLUE,2,1-offset*.10)}</g>')
        e.append(text(25,230,'// a pixel voyage through your contribution map.',13,MUTED))
    save_svg('contribution-snake.svg',1000,245,e)

if __name__=='__main__':
    generate_animated_header(); generate_ocean(); generate_snake()
