import sys, shutil, subprocess, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/src/main/python'))
import native_media
class MediaTests(unittest.TestCase):
    def test_unavailable_and_invalid(self):
        self.assertFalse(native_media.available('/nonexistent'))
        with self.assertRaises(ValueError):native_media.process('/nonexistent','audio',b'abc')
    @unittest.skipUnless(shutil.which('ffmpeg'),'Host FFmpeg absent; Android packaged binary not tested here')
    def test_real_host_media(self):
        exe=shutil.which('ffmpeg')
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'sample.mp4'
            subprocess.run([exe,'-v','error','-y','-f','lavfi','-i','testsrc2=size=128x96:rate=10','-f','lavfi','-i','sine=frequency=440','-t','1','-c:v','mpeg4','-c:a','aac',str(p)],check=True,timeout=30)
            raw=p.read_bytes()
            for action in ('compress','audio','thumbnail'):
                out=native_media.process(exe,action,raw)
                self.assertGreater(len(out),100)
                self.assertTrue(out.startswith(b'\xff\xd8') if action=='thumbnail' else out[4:8]==b'ftyp')
            with self.assertRaises(ValueError):native_media.process(exe,'audio',b'https://example.invalid')
