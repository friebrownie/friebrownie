"""Blue Ocean milestones, evaluated against the current public snapshot."""
import xml.etree.ElementTree as ET
from generate_cards import ASSETS, card_base, rect, text, save_svg, CARD, BLUE, CYAN, WHITE, MUTED, BORDER
NS='{http://www.w3.org/2000/svg}'
def read_metrics(file):
    nodes=[n.text or '' for n in ET.parse(ASSETS/file).getroot().iter(NS+'text')]
    result={}
    for i,label in enumerate(nodes):
        if i and nodes[i-1].rstrip('d').isdigit(): result[label]=int(nodes[i-1].rstrip('d'))
    return result

def generate_achievements():
    stats=read_metrics('stats.svg'); cal=read_metrics('contributions.svg')
    items=[('First Voyage','1 public repo','Repos',1,stats),('Hello World','10 contributions / year','Contributions',10,cal),('Rookie Developer','50 contributions / year','Contributions',50,cal),('Grand Line Explorer','100 contributions / year','Contributions',100,cal),('Code Captain','500 contributions / year','Contributions',500,cal),('Repository Collector','10 public repos','Repos',10,stats),('Open Source Adventurer','1 public PR','PRs',1,stats),('Consistency Master','7-day streak / year','Longest streak',7,cal),('King of the Code','1,000 contributions / year','Contributions',1000,cal)]
    e=card_base(465,'15 // MILESTONES','Blue Ocean achievements')
    for i,(name,desc,key,target,source) in enumerate(items):
        x=25+(i%3)*320; y=90+(i//3)*110; value=source.get(key); unlocked=value is not None and value>=target
        e.append(rect(x,y,310,100,CARD,8)); color=CYAN if unlocked else MUTED
        e.append(text(x+13,y+23,name,14,WHITE,'bold')); e.append(text(x+13,y+45,desc,12,MUTED))
        e.append(rect(x+13,y+55,284,6,BORDER,2))
        if value is not None: e.append(rect(x+13,y+55,284*min(value/target,1),6,BLUE,2))
        e.append(text(x+13,y+83,'UNLOCKED' if unlocked else ('DATA UNAVAILABLE' if value is None else f'{value}/{target}'),12,color,'bold'))
    e.append(text(25,447,'// custom milestones; rolling-year goals may reset. Not official GitHub badges.',12,MUTED))
    save_svg('achievements.svg',1000,465,e)

if __name__=='__main__': generate_achievements()
