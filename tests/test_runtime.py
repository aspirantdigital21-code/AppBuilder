import ast, hashlib, io, json, os, re, subprocess, sys, tempfile, unittest, urllib.request, urllib.error, zipfile
from pathlib import Path
from unittest.mock import patch
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/'app/src/main/python'))
import android_runtime as runtime
import techwadh_core as core

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.info=json.loads(runtime.start(self.tmp.name)); self.origin=self.info['url'].rstrip('/')
    def tearDown(self):
        runtime.stop(); self.tmp.cleanup()
    def request(self,path,body=None,auth=True,cookie=True,origin=None,raw=False):
        h={}
        if cookie:h['Cookie']='TWSession='+self.info['session']
        if auth:h['X-Factory-Token']=core.TOKEN
        if body is not None:
            h['Origin']=self.origin if origin is None else origin; h['Content-Type']='application/octet-stream' if raw else 'application/json'; body=body if raw else json.dumps(body).encode()
        req=urllib.request.Request(self.origin+path,data=body,headers=h)
        try:
            with urllib.request.urlopen(req,timeout=5) as r:return r.status,r.read()
        except urllib.error.HTTPError as e:
            with e:return e.code,e.read()
    def test_original_hash_and_syntax(self):
        p=BASE/'app/src/main/python/techwadh_core.py'; self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),'c7973be0872b55c7500aabafd8423be77c3fd9f8164fc44dc3d09a0f06bd99ab'); ast.parse(p.read_text())
    def test_launch_and_guards(self):
        self.assertEqual(self.request('/',cookie=False)[0],403); self.assertEqual(self.request('/legacy',cookie=False)[0],403)
        st,html=self.request('/'); self.assertEqual(st,200); self.assertIn(b'TECHWADH V14',html); self.assertIn(b'TWExport.postMessage',html); self.assertNotIn(b'__TOKEN__',html)
        self.assertEqual(self.request('/studio/catalog',auth=False)[0],403); self.assertEqual(self.request('/studio/catalog',cookie=False)[0],403)
        self.assertEqual(self.request('/demo',{},origin='null')[0],403); self.assertEqual(self.request('/demo',{},origin='https://example.invalid')[0],403)
        self.assertEqual(json.loads(runtime.start(self.tmp.name)),self.info)
        bad=urllib.request.Request(self.origin+'/',headers={'Host':'example.invalid','Cookie':'TWSession='+self.info['session']})
        with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(bad,timeout=5)
        self.assertEqual(e.exception.code,403);e.exception.close()
    def test_catalog_save_export_and_restore(self):
        c=json.loads(self.request('/studio/catalog')[1]); self.assertEqual(len(c['templates']),15);self.assertEqual(len(c['blocks']),16)
        status,d=self.request('/studio/template',{'kind':'calculator'}); self.assertEqual(status,200); design=json.loads(d)
        status,r=self.request('/studio/save',{'design':design});self.assertEqual(status,200); self.assertTrue(json.loads(r))
        for mode in ('html','website','pwa','android'):
            status,data=self.request('/studio/export',{'design':design,'mode':mode});self.assertEqual(status,200,(mode,data[:100]))
            if mode=='html':self.assertIn(b'<html',data.lower())
            else:
                with zipfile.ZipFile(io.BytesIO(data)) as z:self.assertIsNone(z.testzip());self.assertTrue(z.namelist())
        st,raw=self.request('/v8/backup');self.assertEqual(st,200);self.assertEqual(json.loads(raw)['format'],'techwadh-backup');self.assertNotIn(b'api-vault',raw)
        st,b=self.request('/v8/restore',raw,raw=True);self.assertEqual(st,200);self.assertEqual(json.loads(b)['restored'],0)
    def test_vault_restart(self):
        dummy='TEST_ONLY_dummy_not_a_real_key'; profile={'gemini':{'key':dummy,'account':'','confirmed':True,'models':[['models/gemini-3.5-flash','models/gemini-3.5-flash',16384]]}}
        core.vault_save(profile); self.assertEqual(core.VAULT_FILE.stat().st_mode & 0o777,0o600)
        self.assertNotIn(dummy.encode(),self.request('/v8/backup')[1]); self.assertNotIn(dummy.encode(),self.request('/free/usage')[1]); old=self.info; runtime.stop();self.info=json.loads(runtime.start(self.tmp.name));self.origin=self.info['url'].rstrip('/'); self.assertEqual(old['url'],self.info['url']);self.assertNotEqual(old['session'],self.info['session']);self.assertEqual(core.FREE_KEYS['gemini']['key'],dummy)
    def test_offline_and_disabled_integrations(self):
        self.assertEqual(self.request('/demo',{})[0],200);self.assertEqual(self.request('/creator/file/sha256',b'abc',raw=True)[1].splitlines()[0].decode(),hashlib.sha256(b'abc').hexdigest())
        self.assertEqual(self.request('/device/bridge-pair',{},auth=False)[0],403); self.assertEqual(self.request('/device/bridge-pair',{})[0],200); self.assertEqual(self.request('/device/bridge-stop',{})[0],200); self.assertEqual(self.request('/creator/media/audio',b'abc',raw=True)[0],501)
        self.assertEqual(json.loads(self.request('/creator/capabilities')[1])['ffmpeg'],False)
    def test_free_boundary(self):
        self.assertEqual((core.NEW_OUTPUT_LIMIT,core.EDIT_OUTPUT_LIMIT,core.RETRY_OUTPUT_LIMIT,core.MAX_ATTEMPTS),(16384,32768,65536,4))
        with self.assertRaises(ValueError):core.free_api('paid:generateContent',{})
        with self.assertRaises(ValueError):core.generate('test','auto',True)
        self.assertEqual(self.request('/generate',{'idea':'sample'})[0],400)
    def test_mocked_max_tokens_and_retry(self):
        model='models/gemini-3.5-flash'; core.FREE_MODELS[model]=('gemini',model,65536);core.MODEL_LIMITS[model]=65536;core.AVAILABLE[:]=[model]
        parent=core.save_project('<p>old</p>','old','offline',0); caps=[]
        def fake(path,payload):
            caps.append(payload['generationConfig']['maxOutputTokens'])
            if len(caps)==1:return {'candidates':[{'finishReason':'MAX_TOKENS'}]}
            return {'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'<p>new</p>'}]}}]}
        with patch.object(core,'api',side_effect=fake):
            self.assertEqual(core.generate('edit',model,True,parent)[0],'<p>new</p>')
        self.assertEqual(caps,[32768,65536]);self.assertEqual(core.get_project(parent['id'])['code'],'<p>old</p>')
    def test_mocked_503_and_429(self):
        model='models/gemini-3.5-flash';core.FREE_MODELS[model]=('gemini',model,65536);core.MODEL_LIMITS[model]=65536;core.AVAILABLE[:]=[model]
        success={'candidates':[{'finishReason':'STOP','content':{'parts':[{'text':'<p>ok</p>'}]}}]}
        def error(n):return urllib.error.HTTPError('https://example.invalid',n,'mock',{},io.BytesIO(b'{}'))
        with patch.object(core,'api',side_effect=[error(503),success]),patch.object(core.time,'sleep'):
            self.assertEqual(core.generate('test',model,True)[0],'<p>ok</p>')
        with patch.object(core,'api',side_effect=error(429)) as mocked:
            with self.assertRaisesRegex(ValueError,'429'):core.generate('test',model,True)
            self.assertEqual(mocked.call_count,1)
        core.FREE_RECENT.clear();core.FREE_COOLDOWN.clear()
        with patch.object(core,'free_http',side_effect=error(429)):
            with self.assertRaises(urllib.error.HTTPError):core.free_request('gemini','https://example.invalid')
            with self.assertRaisesRegex(ValueError,'cooldown'):core.free_request('gemini','https://example.invalid')
        core.FREE_RECENT.clear();core.FREE_COOLDOWN.clear()
    def test_mocked_openrouter_price_gate(self):
        alias='openrouter/example/model:free';name='example/model:free';core.FREE_MODELS[alias]=('openrouter',name,8192);core.FREE_KEYS['openrouter']={'key':'TEST_ONLY_dummy_not_a_real_key','account':''}
        payload={'contents':[{'parts':[{'text':'test'}]}],'generationConfig':{'maxOutputTokens':8192}}
        with patch.object(core,'free_request',return_value=({'data':[{'id':name,'pricing':{'prompt':'0','completion':'0.01'}}]},{})) as mocked:
            with self.assertRaisesRegex(ValueError,'price'):core.free_api(alias+':generateContent',payload)
            self.assertEqual(mocked.call_count,1)
    def test_js_syntax(self):
        for route in ('/','/legacy'):
            html=self.request(route)[1].decode(); scripts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script\s*>',html,re.S|re.I)
            # Embedded JS strings use escaped closing tags in the original core.
            self.assertTrue(scripts)
            for script in scripts:
                r=subprocess.run(['node','--check','-'],input=script,text=True,capture_output=True);self.assertEqual(r.returncode,0,r.stderr[:600])

if __name__=='__main__':unittest.main()
