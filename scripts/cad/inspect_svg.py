"""Audit an authorized SVG locally. Output coordinates of bounds, never path data."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

from svgpathtools import parse_path


def inspect(source):
    data=source.read_bytes()
    root=ET.fromstring(data)
    tags=Counter(node.tag.rsplit("}",1)[-1] for node in root.iter())
    paths=[]
    for i,node in enumerate(root.iter()):
        if node.tag.rsplit("}",1)[-1]!="path":
            continue
        subpaths=parse_path(node.attrib["d"]).continuous_subpaths()
        paths.append({"element_index":i,"fill":node.get("fill"),
                      "bounds_xyxy":[[round(v,4) for v in (a,c,b,d)]
                                     for a,b,c,d in (p.bbox() for p in subpaths)],
                      "closed":[p.isclosed() for p in subpaths]})
    return {"sha256":hashlib.sha256(data).hexdigest(),"viewBox":root.get("viewBox"),
            "width":root.get("width"),"height":root.get("height"),"tags":dict(tags),
            "transform_count":sum("transform" in n.attrib for n in root.iter()),
            "paths":paths}


if __name__=="__main__":
    print(json.dumps(inspect(Path(sys.argv[1])),indent=2))
