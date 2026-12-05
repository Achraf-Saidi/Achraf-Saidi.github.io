#!/usr/bin/env python3
"""Static checks for the advisory site. No external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
import math, re, json
from urllib.parse import urlparse, unquote
ROOT=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.refs=[]; self.lang=None; self.headings=0; self.ranges={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        if tag=="html":self.lang=a.get("lang")
        if tag=="h1":self.headings+=1
        for k in ("href","src"):
            if k in a:self.refs.append(a[k])
        if tag=="input" and a.get("type")=="range":self.ranges[a["id"]]=a
def check(path, lang):
    s=path.read_text(encoding="utf-8"); assert "{{" not in s, path
    p=Parser();p.feed(s);assert p.lang==lang and p.headings==1,path
    assert len(p.ids)==len(set(p.ids)),path
    for ref in p.refs:
        if ref.startswith("#"):assert ref[1:] in p.ids,(path,ref)
        elif not urlparse(ref).scheme:
            target=path.parent/unquote(urlparse(ref).path)
            assert target.exists(),(path,ref)
            if target.is_dir(): assert (target/"index.html").is_file(),(path,ref)
    for k in ("volume","minutes","cost","real"):
        assert k in p.ranges and k+"-v" in p.ids,(path,k)
    v,m,c,r=(float(p.ranges[k]["value"]) for k in ("volume","minutes","cost","real"))
    assert math.isclose(v*m/60*c*r/100*12,14472),path
    print("OK",path.relative_to(ROOT))
for lang in ("fr","en","nl","de"):check(ROOT/lang/"index.html",lang)
check(ROOT/"index.html","fr")
pdf=(ROOT/"assets/novalis-blueprint-exemple.pdf").read_bytes()
assert pdf.startswith(b"%PDF-1.4")
offset=int(re.search(rb"startxref\s+(\d+)",pdf).group(1))
assert pdf[offset:offset+4]==b"xref"
for i,m in enumerate(re.findall(rb"^(\d{10}) 00000 n ",pdf,re.M),1):
    assert pdf[int(m):].startswith(str(i).encode()+b" 0 obj")
assert b"/Count 11" in pdf
assert (ROOT/"blueprint-exemple.html").is_file()
print("PDF structure OK; calculations and local landing links OK.")
