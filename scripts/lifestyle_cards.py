import json
from generate_cards import ROOT, card_base, text, rect, save_svg, CARD, BLUE, CYAN, WHITE, MUTED
from visual_enhancements import pixel_icon

CONFIG=ROOT/'config'/'profile.json'
def load_config():
    return json.loads(CONFIG.read_text(encoding='utf-8-sig'))

def collection(filename, section, title, values, icon, empty):
    values=[str(v) for v in values][:12]
    h= max(175,115+((len(values)+1)//2)*75)
    e=card_base(h,section,title)
    if not values:
        e.extend(pixel_icon(icon,40,88,5))
        e.append(text(120,120,empty,16,MUTED))
    for i,value in enumerate(values):
        x=25+(i%2)*480; y=90+(i//2)*75
        e.append(rect(x,y,470,65,CARD,8)); e.extend(pixel_icon(icon,x+12,y+9,4))
        e.append(text(x+76,y+38,value[:39],16,WHITE,'bold'))
    save_svg(filename,1000,h,e)

def generate_lifestyle():
    c=load_config(); f=c['favorites']
    collection('gaming.svg','12 // GAME LIBRARY','Gaming corner',f['games'],'gaming','game library loading...')
    collection('anime.svg','13 // ANIME ARCHIVE','Anime corner',f['anime']+[f'Character: {x}' for x in f.get('characters',[])],'anime','anime library loading...')
    e=card_base(240,'14 // LEGENDARY FUEL','Encebollado counter')
    e.append(rect(25,90,950,130,CARD,8)); e.extend(pixel_icon('food',55,100,9))
    e.append(text(195,125,'ENCEBOLLADO // ECUADOR',18,CYAN,'bold'))
    e.append(text(195,160,'LEGENDARY  /  +100 HP',16,WHITE))
    e.append(text(195,190,'manual counter since v2.0',13,MUTED))
    e.append(text(920,155,str(c['encebollado']['counter']).zfill(3),43,CYAN,'bold','end'))
    e.append(text(920,183,'bowls logged',13,MUTED,anchor='end'))
    save_svg('encebollado.svg',1000,240,e)
    e=card_base(115,'16 // SIGNAL','Profile views')
    e.append(text(975,98,'approximate hits / not unique visitors',13,MUTED,anchor='end'))
    save_svg('visitors.svg',1000,115,e)

if __name__=='__main__': generate_lifestyle()
