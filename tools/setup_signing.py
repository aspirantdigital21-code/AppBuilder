"""One-time owner-local key generation; no packages installed, no secret output."""
import base64, hashlib, json, os, secrets, shutil, subprocess, sys
from pathlib import Path
REPO='aspirantdigital21-code/AppBuilder'
HOME=Path.home()/'.techwadh-signing-v14'
NAMES={'TW_SIGNING_P12','TW_SIGNING_PASSWORD','TW_SIGNER_SHA256'}
def run(args, data=None):
    p=subprocess.run(args,input=data,capture_output=True,check=False,timeout=90)
    if p.returncode: raise RuntimeError('Command failed: '+args[0]+'; verify existing authentication/permissions. No secrets printed.')
    return p.stdout

def main():
    if not shutil.which('gh') or not shutil.which('openssl'): raise RuntimeError('Existing gh and openssl required. No packages installed. Use owner-controlled machine if missing.')
    owner=json.loads(run(['gh','api','user']))['login']
    if owner!=REPO.split('/')[0]: raise RuntimeError('Wrong authenticated GitHub account.')
    found={x['name'] for x in json.loads(run(['gh','secret','list','--repo',REPO,'--json','name']))}&NAMES
    if found==NAMES:
        print('Signing secrets already configured; no key rotation. Keep original private backup.');return
    if found and not (HOME/'signing.p12').is_file(): raise RuntimeError('Existing partial signing secrets but no local backup: stop; recover original key.')
    os.umask(0o077); HOME.mkdir(mode=0o700,exist_ok=True)
    if not (HOME/'signing.p12').is_file():
        if any(HOME.iterdir()): raise RuntimeError('Incomplete local key setup; inspect/recover before generating another key.')
        password=secrets.token_urlsafe(36); (HOME/'password').write_text(password)
        pf='file:'+str(HOME/'password'); pem=HOME/'private.pem'; cert=HOME/'certificate.pem'
        run(['openssl','req','-x509','-newkey','rsa:3072','-sha256','-days','10950','-subj','/CN=TECHWADH Android Release','-keyout',str(pem),'-out',str(cert),'-passout',pf])
        outpass=HOME/'export-password';outpass.write_text(password)
        try: run(['openssl','pkcs12','-export','-inkey',str(pem),'-in',str(cert),'-name','techwadh','-out',str(HOME/'signing.p12'),'-passin',pf,'-passout','file:'+str(outpass)])
        finally: outpass.unlink(missing_ok=True)
        pem.unlink()
    cert=run(['openssl','x509','-in',str(HOME/'certificate.pem'),'-outform','DER']); digest=hashlib.sha256(cert).hexdigest()
    (HOME/'signer.sha256').write_text(digest+'\n')
    values={'TW_SIGNING_P12':base64.b64encode((HOME/'signing.p12').read_bytes()),'TW_SIGNING_PASSWORD':(HOME/'password').read_bytes(),'TW_SIGNER_SHA256':digest.encode()}
    # Never rotate existing complete secrets; partial retry uses same locally generated key.
    for key,value in values.items():
        if key not in found:run(['gh','secret','set',key,'--repo',REPO],value)
    print('Permanent signing secrets configured. Certificate SHA-256:',digest,'\nPrivate backup directory:',HOME,'\nKeep an encrypted offline backup; do not share or delete.')
if __name__=='__main__':
    try: main()
    except (RuntimeError,OSError,ValueError,subprocess.SubprocessError) as e: print('FAILED:',str(e) if isinstance(e,RuntimeError) else type(e).__name__,file=sys.stderr);sys.exit(1)
