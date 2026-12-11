import unittest, wave, re, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class PremiumUITests(unittest.TestCase):
    def test_click_sample(self):
        with wave.open(str(ROOT/'app/src/main/res/raw/tw_click.wav'),'rb') as w:
            self.assertEqual((w.getnchannels(),w.getsampwidth(),w.getframerate()),(1,2,22050))
            self.assertGreater(w.getnframes(),400)
            self.assertLess(w.getnframes(),2205)
            self.assertNotEqual(w.readframes(w.getnframes()),b'\0'*(w.getnframes()*2))
    def test_premium_js(self):
        from android_runtime import _port_page
        import techwadh_core as core
        for page in (core.PAGE,core.STUDIO_PAGE):
            html=_port_page(page)
            self.assertIn('id="twPhaseOne"',html)
            self.assertIn("header.after(row)",html)
            self.assertIn("V14.0.4",html)
            self.assertIn("height:100%!important",html)
            self.assertIn("window.twDisplaySync",html)
            self.assertIn("tw-density-compact",html)
            self.assertIn("Exit fullscreen",html)
            self.assertIn("pointercancel",html)
            self.assertIn("twSearchDialog",html)
            self.assertIn("tw-power-pins-v1:",html)
            self.assertIn("Compare previous revision",html)
            js=re.findall(r'<script>(.*?)</script>',html,re.S)[-1]
            r=subprocess.run(['node','--check','-'],input=js,text=True,capture_output=True)
            self.assertEqual(r.returncode,0,r.stderr)
