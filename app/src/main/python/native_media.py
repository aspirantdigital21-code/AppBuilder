"""Bounded, local-only FFmpeg operations; executable comes from installed APK."""
import subprocess, tempfile, os
from pathlib import Path
MAX_OUT=48*1024*1024

def available(exe):
    return bool(exe and Path(exe).is_file() and os.access(exe, os.X_OK))

def process(exe, action, raw):
    if not available(exe): raise ValueError('Bundled media engine unavailable on this device.')
    if not 0<len(raw)<=32*1024*1024: raise ValueError('Invalid input size.')
    if len(raw)>12 and raw[4:8]==b'ftyp': fmt='mov'
    elif raw.startswith(b'\x1a\x45\xdf\xa3'): fmt='matroska'
    else: raise ValueError('Select MP4/MOV or WebM/MKV video.')
    if action not in ('compress','audio','thumbnail'): raise ValueError('Unknown media operation.')
    with tempfile.TemporaryDirectory(prefix='tw-media-') as tmp:
        src=Path(tmp)/'input'; src.write_bytes(raw)
        dst=Path(tmp)/{'compress':'video.mp4','audio':'audio.m4a','thumbnail':'thumbnail.jpg'}[action]
        args=[exe,'-nostdin','-hide_banner','-loglevel','error','-y','-protocol_whitelist','file,pipe','-max_alloc','67108864','-threads','2','-f',fmt,'-i',str(src),'-t','120','-filter_threads','1']
        scale="scale=w='min(720,iw)':h=-2"
        if action=='compress': args+=['-map','0:v:0','-map','0:a:0?','-vf',scale,'-c:v','mpeg4','-q:v','6','-pix_fmt','yuv420p','-threads','2','-c:a','aac','-b:a','96k','-movflags','+faststart']
        elif action=='audio': args+=['-map','0:a:0','-vn','-c:a','aac','-b:a','128k']
        else: args+=['-map','0:v:0','-frames:v','1','-vf',scale,'-c:v','mjpeg','-q:v','3','-f','image2']
        args+=['-fs',str(MAX_OUT),str(dst)]
        try: result=subprocess.run(args,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90,check=False)
        except (OSError,subprocess.TimeoutExpired) as e: raise ValueError('Media engine failed or exceeded 90 seconds.') from e
        if result.returncode or not dst.is_file() or not 0<dst.stat().st_size<MAX_OUT: raise ValueError('Media conversion failed or output limit reached.')
        return dst.read_bytes()
