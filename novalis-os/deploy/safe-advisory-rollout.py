#!/usr/bin/env python3
"""Publish only the public Novalis site, with a pinned commit and automatic rollback.
Run as an authorized VPS operator. Does not restart services or alter databases.
"""
import argparse, http.client, os, re, secrets, shutil, socket, ssl, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path("/var/www/novalis-ai")
REPO="https://github.com/Achraf-Saidi/Achraf-Saidi.github.io.git"
HOST="www.novalisai.com"

def https(host,path):
    c=http.client.HTTPSConnection("127.0.0.1",timeout=20,context=ssl.create_default_context())
    c.sock=c._context.wrap_socket(socket.create_connection(("127.0.0.1",443),timeout=20),server_hostname=host)
    try:
        c.request("GET",path,headers={"Host":host,"Cache-Control":"no-cache"})
        r=c.getresponse()
        return r.status,r.read()
    finally:c.close()

def pointer(target):
    tmp=ROOT/(".advisory-next-"+secrets.token_hex(5))
    tmp.symlink_to(target)
    os.replace(tmp,ROOT/"current")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--commit",required=True)
    parser.add_argument("--publish",action="store_true",help="Without this flag, prepare and validate only.")
    args=parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}",args.commit):parser.error("Use a full pinned Git commit SHA.")
    if not (ROOT/"current").is_symlink():raise RuntimeError("Unexpected public deployment layout; stop.")
    old=(ROOT/"current").resolve(strict=True)
    releases=(ROOT/"releases").resolve(strict=True)
    if old.parent!=releases:raise RuntimeError("Current release not in expected releases directory.")
    if https("app.novalisai.com","/healthz")[0]!=200:raise RuntimeError("Novalis OS is not healthy before publishing.")
    if https(HOST,"/fr/")[0]!=200:raise RuntimeError("Existing public site is not healthy.")
    new=releases/(args.commit+"-advisory-"+secrets.token_hex(4))
    with tempfile.TemporaryDirectory(prefix="novalis-advisory-") as directory:
        checkout=Path(directory)/"source"
        subprocess.run(["git","init",str(checkout)],check=True)
        subprocess.run(["git","-C",str(checkout),"fetch","--depth=1",REPO,args.commit],check=True)
        subprocess.run(["git","-C",str(checkout),"checkout","--detach","FETCH_HEAD"],check=True)
        actual=subprocess.check_output(["git","-C",str(checkout),"rev-parse","HEAD"],text=True).strip()
        if actual!=args.commit:raise RuntimeError("Commit mismatch.")
        subprocess.run([sys.executable,str(checkout/"novalis-os/deploy/prepare-public.py"),"--output",str(new),"--site-url","https://www.novalisai.com","--api-origin","https://app.novalisai.com","--portal-url","https://app.novalisai.com/os/"],check=True)
        # Reuse the static checker against the source build, separately from the isolated release.
        subprocess.run([sys.executable,str(checkout/"novalisai/advisory.py")],check=True)
        subprocess.run([sys.executable,str(checkout/"novalisai/qa/advisory-check.py")],check=True)
    old_pages={str(x.relative_to(old)) for x in old.rglob("*.html")}
    new_pages={str(x.relative_to(new)) for x in new.rglob("*.html")}
    if old_pages-new_pages:raise RuntimeError("Existing public pages would be lost: "+str(sorted(old_pages-new_pages)[:10]))
    checks={"/":"index.html","/fr/":"fr/index.html","/en/":"en/index.html","/nl/":"nl/index.html","/de/":"de/index.html","/blueprint-exemple.html":"blueprint-exemple.html","/assets/novalis-blueprint-exemple.pdf":"assets/novalis-blueprint-exemple.pdf","/assets/advisory.css":"assets/advisory.css","/fr/suivi/":"fr/suivi/index.html"}
    for f in checks.values():
        if not (new/f).is_file():raise RuntimeError("Missing new release file: "+f)
    for x in [new,*new.rglob("*")]:x.chmod(0o755 if x.is_dir() else 0o644)
    if not args.publish:
        print("Prepared release only:",new)
        return
    if (ROOT/"current").resolve(strict=True)!=old:raise RuntimeError("Concurrent deployment detected.")
    pointer(new)
    try:
        for route,f in checks.items():
            status,body=https(HOST,route)
            if status!=200 or body!=(new/f).read_bytes():raise RuntimeError("Published content mismatch: "+route)
        if https("app.novalisai.com","/healthz")[0]!=200:raise RuntimeError("Novalis OS health changed.")
    except Exception:
        pointer(old)
        if https(HOST,"/fr/")[0]!=200:raise RuntimeError("Rollback health verification failed.")
        raise
    print("Published:",new)
    print("Previous release retained:",old)

if __name__=="__main__":main()
