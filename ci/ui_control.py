"""Resolve a visible, clickable TECHWADH UIAutomator control without guessing coordinates."""
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

PACKAGE = 'com.techwadh.studio'

def normalize(s):
    s = unicodedata.normalize('NFKC', s or '').casefold()
    return ' '.join(re.findall(r'\w+', s, flags=re.UNICODE))

def locate(root, label):
    expected = normalize(label)
    parents = {child: parent for parent in root.iter() for child in parent}
    hits = set()
    for node in root.iter('node'):
        if node.get('package') != PACKAGE:
            continue
        if expected not in {normalize(node.get('text')), normalize(node.get('content-desc'))}:
            continue
        target = node
        while target is not None and target.get('package') == PACKAGE:
            if target.get('clickable') == 'true' and target.get('enabled') != 'false':
                bounds = re.fullmatch(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]', target.get('bounds', ''))
                if bounds:
                    x1, y1, x2, y2 = map(int, bounds.groups())
                    if x2 > x1 and y2 > y1:
                        hits.add(((x1+x2)//2,(y1+y2)//2))
                break
            target = parents.get(target)
    if len(hits) != 1:
        return None
    return hits.pop()

def main():
    root = ET.parse(sys.argv[1]).getroot()
    result = locate(root, sys.argv[2])
    if result is None:
        raise SystemExit(1)
    print(*result)

if __name__ == '__main__':
    main()
