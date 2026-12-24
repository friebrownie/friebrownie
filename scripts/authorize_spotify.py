"""Run locally only. Register http://127.0.0.1:8765/callback in your Spotify app."""
import base64, getpass, json, secrets, webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlencode, urlsplit, parse_qs
from urllib.request import Request, urlopen
from urllib.error import HTTPError

REDIRECT='http://127.0.0.1:8765/callback'

def main():
    cid=input('Spotify Client ID: ').strip(); secret=getpass.getpass('Spotify Client Secret: ').strip()
    if not cid or not secret: raise SystemExit('Missing credentials')
    state=secrets.token_urlsafe(32); result={}
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            parsed=urlsplit(self.path); q=parse_qs(parsed.query)
            if parsed.path!='/callback' or q.get('state',[''])[0]!=state:
                self.send_error(400,'Invalid callback'); return
            result.update(q); self.send_response(200); self.end_headers(); self.wfile.write(b'Authorization received. Return to your terminal.')
    url='https://accounts.spotify.com/authorize?'+urlencode({'client_id':cid,'response_type':'code','redirect_uri':REDIRECT,'scope':'user-read-currently-playing user-read-recently-played','state':state,'show_dialog':'true'})
    with HTTPServer(('127.0.0.1',8765),Handler) as server:
        server.timeout=1
        print('Open the Spotify authorization page in your browser. Ctrl+C cancels.')
        webbrowser.open(url)
        while not result: server.handle_request()
    if 'code' not in result: raise SystemExit('Authorization declined or failed')
    auth=base64.b64encode(f'{cid}:{secret}'.encode()).decode()
    req=Request('https://accounts.spotify.com/api/token',data=urlencode({'grant_type':'authorization_code','code':result['code'][0],'redirect_uri':REDIRECT}).encode(),headers={'Authorization':'Basic '+auth,'Content-Type':'application/x-www-form-urlencoded'})
    try:
        with urlopen(req,timeout=20) as r: token=json.loads(r.read())['refresh_token']
    except HTTPError as e: raise SystemExit(f'Spotify token exchange failed: HTTP {e.code}') from None
    print('\nCopy this value directly into the GitHub Actions secret SPOTIFY_REFRESH_TOKEN. Do not share it or commit it:')
    print(token)

if __name__=='__main__': main()
