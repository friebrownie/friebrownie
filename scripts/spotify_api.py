"""OAuth refresh; never persist credentials or access tokens."""
import os, json, base64
from urllib.request import Request, urlopen
from urllib.parse import urlencode, urlsplit
from datetime import datetime, timezone
from html import escape
from io import BytesIO
from PIL import Image
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from generate_cards import ROOT, card_base, rect, text, save_svg, CARD, CYAN, WHITE, MUTED
from visual_enhancements import pixel_icon
from lifestyle_cards import load_config

def request(url, token):
    with urlopen(Request(url,headers={'Authorization':'Bearer '+token}),timeout=15) as r:
        return json.loads(r.read()) if r.status!=204 else None

def get_track():
    cid,secret,refresh=(os.getenv(k) for k in ('SPOTIFY_CLIENT_ID','SPOTIFY_CLIENT_SECRET','SPOTIFY_REFRESH_TOKEN'))
    if not all((cid,secret,refresh)): return None,'Spotify not connected'
    auth=base64.b64encode(f'{cid}:{secret}'.encode()).decode()
    req=Request('https://accounts.spotify.com/api/token',data=urlencode({'grant_type':'refresh_token','refresh_token':refresh}).encode(),headers={'Authorization':'Basic '+auth,'Content-Type':'application/x-www-form-urlencoded'})
    try:
        with urlopen(req,timeout=15) as r: token=json.loads(r.read())['access_token']
        now=request('https://api.spotify.com/v1/me/player/currently-playing',token)
        if now and now.get('item') and now['item'].get('type')=='track':
            track=now['item']; track['_progress_ms']=now.get('progress_ms')
            return track,'Playing at last refresh' if now.get('is_playing') else 'Paused at last refresh'
        recent=request('https://api.spotify.com/v1/me/player/recently-played?limit=1',token)
        if recent and recent.get('items'): return recent['items'][0]['track'],'Last played at refresh'
        return None,'No recent track available'
    except (HTTPError,URLError,ValueError,KeyError,TimeoutError) as exc:
        print('[WARN] Spotify unavailable:',type(exc).__name__,getattr(exc,'code',''))
        return None,'Spotify temporarily unavailable'

def artwork(track):
    # Embed the original album image without filters or cropping.
    images=track.get('album',{}).get('images',[])
    for item in reversed(images):
        url=item.get('url',''); parsed=urlsplit(url)
        if parsed.scheme!='https' or parsed.hostname!='i.scdn.co': continue
        try:
            with urlopen(url,timeout=10) as r: data=r.read(2_000_001)
            if len(data)>2_000_000: continue
            with Image.open(BytesIO(data)) as im:
                im.thumbnail((120,120)); out=BytesIO(); im.convert('RGB').save(out,format='PNG')
            return '<image x="45" y="100" width="88" height="88" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,'+base64.b64encode(out.getvalue()).decode()+'"/>'
        except (OSError,ValueError,URLError): continue
    return None

def update_track_link(track):
    p=ROOT/'README.md'; s=p.read_text(encoding='utf-8')
    url=(track or {}).get('external_urls',{}).get('spotify','')
    if not re.fullmatch(r'https://open\.spotify\.com/track/[A-Za-z0-9]+',url): url='https://open.spotify.com/'
    link=f'<a href="{escape(url,quote=True)}">Listen on Spotify</a>'
    s=re.sub(r'(?<=<!-- SPOTIFY_LINK_START -->).*?(?=<!-- SPOTIFY_LINK_END -->)',lambda _: '\n'+link+'\n',s,flags=re.S)
    p.write_text(s,encoding='utf-8')

def generate_spotify(offline=False):
    track,status=(None,'Spotify not connected in local preview') if offline else get_track()
    e=card_base(220,'10 // SOUNDTRACK','Music station')
    e.append(rect(25,90,950,105,CARD,8))
    cover=artwork(track) if track else None
    if cover: e.append(cover)
    else: e.extend(pixel_icon('music',45,102,7))
    e.append(text(150,120,status,14,CYAN,'bold'))
    if track:
        e.append(text(150,150,track.get('name','Unknown track')[:70],20,WHITE,'bold'))
        e.append(text(150,177,(', '.join(a['name'] for a in track.get('artists',[]))+' / '+track.get('album',{}).get('name',''))[:85],13,MUTED))
        duration=track.get('duration_ms') or 0; progress=track.get('_progress_ms')
        if duration and progress is not None:
            e.append(rect(150,185,800,4,'#1E3048',2)); e.append(rect(150,185,800*min(1,max(0,progress/duration)),4,CYAN,2))
    else:
        artists=load_config()['favorites'].get('artists',[])
        e.append(text(150,150,' / '.join(artists)[:70] or 'life sounds better with music.',19,WHITE,'bold'))
        e.append(text(150,177,'Configure Spotify to show your listening history.' if 'not connected' in status else 'Listening data is not available at this refresh.',13,MUTED))
    e.append(text(25,210,'Spotify / '+(datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC') if track else 'no track snapshot'),11,MUTED))
    save_svg('spotify.svg',1000,220,e)
    if not offline: update_track_link(track)

if __name__=='__main__': generate_spotify()
