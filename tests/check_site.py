#!/usr/bin/env python3
"""Pre-launch checks against the build brief. Usage: python3 tests/check_site.py [public_dir]"""
import json, os, re, sys, html
from html.parser import HTMLParser
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "public"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from site_data import MENU, PENDING

errors, warns = [], []
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.h1 = 0; s.title = ""; s._t = False; s.meta = {}; s.links = []; s.alts = {}; s.ld = []; s._ld = False; s.text = []; s.canon = None; s.imgs = []
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "h1": s.h1 += 1
        if tag == "title": s._t = True
        if tag == "meta" and a.get("name"): s.meta[a["name"]] = a.get("content", "")
        if tag == "a" and a.get("href"): s.links.append(a["href"])
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"): s.alts[a["hreflang"]] = a["href"]
        if tag == "link" and a.get("rel") == "canonical": s.canon = a["href"]
        if tag == "script" and a.get("type") == "application/ld+json": s._ld = True; s.ld.append("")
        if tag == "img": s.imgs.append(a)
    def handle_endtag(s, tag):
        if tag == "title": s._t = False
        if tag == "script": s._ld = False
    def handle_data(s, d):
        if s._t: s.title += d
        if s._ld: s.ld[-1] += d
        else: s.text.append(d)

pages = {}
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if f.endswith(".html"):
            rel = "/" + os.path.relpath(os.path.join(dp, f), ROOT).replace("index.html", "")
            p = P(); src = open(os.path.join(dp, f), encoding="utf-8").read(); p.feed(src); p.src = src
            pages[rel] = p

site = PENDING["site_url"].rstrip("/")
for rel, p in sorted(pages.items()):
    is404 = rel == "/404.html"
    if p.h1 != 1: errors.append(f"{rel}: {p.h1} h1")
    if len(p.title) > 60: errors.append(f"{rel}: title {len(p.title)} chars: {p.title}")
    d = html.unescape(p.meta.get("description", ""))
    if not is404 and not (120 <= len(d) <= 160): warns.append(f"{rel}: description {len(d)} chars")
    if re.search(r"[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]", p.src): errors.append(f"{rel}: Arabic/Urdu script found")
    for img in p.imgs:
        if "width" not in img or "height" not in img: errors.append(f"{rel}: img without size {img.get('src')}")
    if not is404:
        if p.canon != site + rel: errors.append(f"{rel}: canonical {p.canon}")
        if set(p.alts) != {"en", "az", "x-default"}: errors.append(f"{rel}: hreflang {p.alts}")
        for lang, href in p.alts.items():
            if href.replace(site, "") not in pages: errors.append(f"{rel}: hreflang {lang} → missing {href}")
    for block in p.ld:
        try: json.loads(block)
        except Exception as ex: errors.append(f"{rel}: bad JSON-LD {ex}")
    for href in p.links:
        if href.startswith("/") and not href.startswith("//"):
            target = href.split("#")[0]
            if target.endswith(".pdf"):
                if not os.path.exists(os.path.join(ROOT, target.lstrip("/"))): errors.append(f"{rel}: missing {href}")
            elif target not in pages: errors.append(f"{rel}: broken link {href}")
    body = " ".join(p.text)
    if not PENDING["halal_confirmed"] and re.search(r"halal", body + p.title + d, re.I):
        errors.append(f"{rel}: mentions halal but halal_confirmed is False")
    if not PENDING["whatsapp_confirmed"] and "wa.me" in p.src: errors.append(f"{rel}: WhatsApp link but not confirmed")

def price_strings(pr):
    if isinstance(pr, tuple): return [f"{x} ₼" for x in pr]
    if isinstance(pr, dict): return [f"{pr['half']} ₼", f"{pr['full']} ₼"]
    return [f"{pr} ₼"]
for mp in ("/menu/", "/az/menyu/"):
    src = pages[mp].src
    n = 0
    for sec in MENU:
        m = re.search(rf'<section class="menu-sec" id="{sec["id"]}".*?</section>', src, re.S)
        if not m: errors.append(f"{mp}: section {sec['id']} missing"); continue
        chunk = m.group(0)
        for it in sec["items"]:
            name = html.escape(it["name"])
            m2 = re.search(rf">{re.escape(name)}(<small|</)", chunk); i = m2.start() if m2 else -1
            if i < 0: errors.append(f"{mp}: {it['name']} missing"); continue
            row = chunk[i: chunk.find("</tr>" if sec.get("sizes") else "</li>", i)]
            for ps in price_strings(it["price"]):
                if ps not in row: errors.append(f"{mp}: {it['name']} price {ps} not found")
            n += 1
    if n != 129: errors.append(f"{mp}: {n} items, expected 129")
    ld = [json.loads(b) for b in pages[mp].ld]
    menu = [x for x in ld if x.get("@type") == "Menu"][0]
    cnt = sum(len(s["hasMenuItem"]) for s in menu["hasMenuSection"])
    if cnt != 129: errors.append(f"{mp}: schema {cnt} items")

print(f"{len(pages)} pages checked")
for w in warns: print("WARN ", w)
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)
