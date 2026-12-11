"""Process-local Android runtime; original V13.3 core stays byte-for-byte intact."""
import json
import errno
import secrets
import threading
from http.cookies import SimpleCookie
from pathlib import Path
from http.server import ThreadingHTTPServer
import techwadh_core as core
import native_media
from premium_ui import PREMIUM_UI
_media_exe=None

# Original core remains byte-for-byte intact; only the Android runtime redirects its media call.
def _media(action, raw): return native_media.process(_media_exe, action, raw)
core.v7_media=_media

_lock = threading.RLock()
_server = None
_thread = None
_session = None
_root = None

# Main-frame-only native messages are further restricted by AndroidX WebKit.
EXPORT_JS = r'''<script>(()=>{let busy=false;async function save(a){if(busy)return;busy=true;try{if(!window.TWExport)throw Error('Native export unavailable on this WebView');const blob=await (await fetch(a.href)).blob();if(blob.size<1||blob.size>48*1024*1024)throw Error('Export must be 1 byte–48 MiB');TWExport.postMessage(JSON.stringify({type:'begin',name:a.download,mime:blob.type,size:blob.size}));for(let i=0;i<blob.size;i+=131072){const data=await new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(blob.slice(i,i+131072))});TWExport.postMessage(JSON.stringify({type:'chunk',data}));}TWExport.postMessage(JSON.stringify({type:'end'}));}catch(err){try{TWExport.postMessage(JSON.stringify({type:'abort'}))}catch(_){}alert('Export failed: '+err.message)}finally{busy=false}}function match(a){return a&&a.hasAttribute('download')&&a.href.startsWith('blob:')}const click=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(match(this)){save(this);return}return click.call(this)};document.addEventListener('click',e=>{const a=e.target.closest?.('a[download]');if(match(a)){e.preventDefault();save(a)}},true)})();</script>'''


def _port_page(page):
    page = page.replace('V13.3', 'V14').replace('FFmpeg missing — Termux: pkg install ffmpeg','Native media processing not available in this build')
    head, sep, tail = page.rpartition('</body>')
    return head + EXPORT_JS + PREMIUM_UI + sep + tail if sep else page + EXPORT_JS + PREMIUM_UI

class AndroidHandler(core.Handler):
    def session_ok(self):
        try:
            cookie=SimpleCookie(); cookie.load(self.headers.get('Cookie',''))
            return self.host_ok() and _session is not None and 'TWSession' in cookie and secrets.compare_digest(cookie['TWSession'].value,_session)
        except (ValueError, TypeError): return False
        except Exception: return False
    def setup(self):
        super().setup(); self.connection.settimeout(35)
    def do_GET(self):
        if not self.session_ok(): return self.send(403,{'error':'Forbidden'})
        if self.path=='/creator/capabilities':
            if not self.authorized(): return self.send(403,{'error':'Forbidden'})
            return self.send(200,{'ffmpeg':native_media.available(_media_exe),'upload_max':core.V7_UPLOAD_MAX})
        return super().do_GET()
    def do_POST(self):
        # Explicitly paired external worker has its own short-lived token, never the app session.
        if self.path in ('/bridge/poll','/bridge/result'): return super().do_POST()
        if not self.session_ok() or not self.authorized() or self.headers.get('Origin')!=f'http://{core.HOST}:{core.PORT}':
            return self.send(403,{'error':'Forbidden'})
        if self.path.startswith('/creator/media/') and not native_media.available(_media_exe):
            return self.send(501,{'error':'Bundled media engine unavailable on this device.'})
        return super().do_POST()

def start(files_dir, media_exe=None):
    global _server,_thread,_session,_root,_media_exe
    with _lock:
        root=Path(files_dir).resolve()
        if _server:
            if root!=_root: raise RuntimeError('Runtime already uses another workspace')
            return json.dumps({'url':f'http://127.0.0.1:{core.PORT}/','session':_session})
        _media_exe=media_exe
        root.mkdir(mode=0o700,parents=True,exist_ok=True)
        core.DATA=root/'.ai_app_factory_v3'; core.VAULT_DIR=root/'.techwadh-private'; core.VAULT_FILE=core.VAULT_DIR/'api-vault.json'
        core.init_store(); core.vault_restore()
        if 'TWExport.postMessage' not in core.STUDIO_PAGE:
            core.STUDIO_PAGE=_port_page(core.STUDIO_PAGE); core.PAGE=_port_page(core.PAGE)
        portfile=root/'.tw-port'
        try: preferred=int(portfile.read_text()); assert 1024<=preferred<=65535
        except (OSError, ValueError, AssertionError): preferred=14873
        for candidate in dict.fromkeys((preferred,14873,14874,0)):
            try: server=ThreadingHTTPServer(('127.0.0.1',candidate),AndroidHandler); break
            except OSError as e:
                if e.errno!=errno.EADDRINUSE: raise
        portfile.write_text(str(server.server_address[1]))
        core.PORT=server.server_address[1]; core.TOKEN=secrets.token_urlsafe(32); _session=secrets.token_urlsafe(32); _root=root
        _server=server; _thread=threading.Thread(target=server.serve_forever,daemon=True,name='techwadh-http'); _thread.start()
        return json.dumps({'url':f'http://127.0.0.1:{core.PORT}/','session':_session})

def stop():
    global _server,_thread,_session,_root,_media_exe
    with _lock:
        if not _server: return
        core.bridge_stop(); _media_exe=None
        _server.shutdown(); _server.server_close(); _thread.join(5)
        _server=_thread=_session=_root=None
        with core.FREE_LOCK:
            core.FREE_KEYS.clear(); core.FREE_MODELS.clear(); core.MODEL_LIMITS.clear(); core.FREE_CACHE.clear(); core.VAULT_SAVED.clear(); core.AVAILABLE.clear()
