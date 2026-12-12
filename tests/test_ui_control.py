import importlib.util
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

spec = importlib.util.spec_from_file_location('ui_control', Path(__file__).resolve().parents[1]/'ci/ui_control.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class UIControlTests(unittest.TestCase):
    def test_decorated_text(self):
        root = ET.fromstring('<hierarchy><node package="com.techwadh.studio" text="◉  Touch feedback" clickable="true" enabled="true" bounds="[10,20][110,60]"/></hierarchy>')
        self.assertEqual(module.locate(root,'Touch feedback'), (60,40))
    def test_nested_label(self):
        root = ET.fromstring('<hierarchy><node package="com.techwadh.studio" clickable="true" bounds="[0,0][100,40]"><node package="com.techwadh.studio" content-desc="Pin Templates · Create" clickable="false" bounds="[5,5][80,30]"/></node></hierarchy>')
        self.assertEqual(module.locate(root,'Pin Templates · Create'),(50,20))
        self.assertIsNone(module.locate(root,'Unpin Templates · Create'))
    def test_reject_other_app_or_disabled(self):
        root = ET.fromstring('<hierarchy><node package="other" text="Fullscreen" clickable="true" bounds="[0,0][100,40]"/><node package="com.techwadh.studio" text="Fullscreen" clickable="true" enabled="false" bounds="[0,0][100,40]"/></hierarchy>')
        self.assertIsNone(module.locate(root,'Fullscreen'))
    def test_reject_ambiguous(self):
        root = ET.fromstring('<hierarchy><node package="com.techwadh.studio" text="Fullscreen" clickable="true" bounds="[0,0][100,40]"/><node package="com.techwadh.studio" text="Fullscreen" clickable="true" bounds="[0,50][100,90]"/></hierarchy>')
        self.assertIsNone(module.locate(root,'Fullscreen'))
