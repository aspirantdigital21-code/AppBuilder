import hashlib, json, os, re, zipfile
from pathlib import Path
p=Path('delivery/TECHWADH-V14-release.apk'); tmp=Path(os.environ['RUNNER_TEMP'])
sig=(tmp/'tw-signature.txt').read_text(); badging=(tmp/'tw-badging.txt').read_text()
cert=re.search(r'Signer #1 certificate SHA-256 digest:\s*([0-9a-fA-F]{64})',sig)
assert cert and cert.group(1).lower()==os.environ['TW_SIGNER_SHA256'].lower(), 'Unexpected signer certificate'
assert re.search(r'Verified using v[23] scheme[^:]*: true',sig), 'APK signing evidence missing'
assert "package: name='com.techwadh.studio' versionCode='140003' versionName='14.0.3'" in badging
assert "sdkVersion:'24'" in badging and "targetSdkVersion:'35'" in badging
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    abis=sorted({n.split('/')[1] for n in z.namelist() if n.startswith('lib/') and len(n.split('/'))>2})
    assert abis==['arm64-v8a','x86_64'], abis
    assert not any('api-vault.json' in n or '.keystore' in n for n in z.namelist())
    assert any(n.startswith('assets/chaquopy/') for n in z.namelist())
    assert all(f'lib/{abi}/libtwffmpeg.so' in z.namelist() for abi in abis), 'Bundled media engine missing'
    assert 'assets/third-party/FFmpeg-LGPL-2.1.txt' in z.namelist()
sha=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
report={'repo':os.environ['GITHUB_REPOSITORY'],'commit':os.environ['GITHUB_SHA'],'run_id':int(os.environ['GITHUB_RUN_ID']),'run_attempt':int(os.environ['GITHUB_RUN_ATTEMPT']),'apk':p.name,'size':p.stat().st_size,'sha256':sha,'signature':'PASS','signer_sha256':cert.group(1).lower(),'package':'com.techwadh.studio','version_code':140003,'version_name':'14.0.3','min_sdk':24,'target_sdk':35,'abis':abis,'apksigner_output':sig,'badging':badging,'test_scope':'Linux backend tests + Android build + APK signature/metadata; emulator evidence recorded separately if run','signing':'persistent secret-managed PKCS12; expected certificate matched'}
(p.parent/'SHA256SUMS.txt').write_text(f'{sha}  {p.name}\n')
(p.parent/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('APK signature and metadata verified; no runtime/device test claimed.')
