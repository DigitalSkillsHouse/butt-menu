#!/usr/bin/env python3
"""Static site generator for butt-karahi-baku.

    python3 src/build.py            # writes ./public
    python3 src/build.py --out DIR

Pages, prices, schema, sitemap and icons all come from site_data.py,
blog_posts.py and the assets in src/assets. No third-party runtime
dependencies except Pillow (for the icon set).
"""
import argparse
import html
import json
import os
import shutil
import sys
from datetime import date

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from site_data import BUSINESS, MAPS_QUERY, MENU, PENDING, SIGNATURES, find_item, section  # noqa: E402
import blog_posts  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
BUILD_DATE = date.today().isoformat()
SITE = PENDING["site_url"].rstrip("/")
HALAL = PENDING["halal_confirmed"]
WA = PENDING["whatsapp_confirmed"]
PHONE = BUSINESS["phone_display"]
TEL = "tel:" + BUSINESS["phone_e164"]
WA_URL = "https://wa.me/" + BUSINESS["phone_e164"].lstrip("+")
YEAR = date.today().year
PDF_PATH = "/menu/Butt-Karahi-Baku-Menu.pdf"
from urllib.parse import quote_plus  # noqa: E402

DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=" + quote_plus(MAPS_QUERY)
MAP_EMBED = "https://maps.google.com/maps?q=" + quote_plus(MAPS_QUERY) + "&z=16&output=embed"

e = html.escape

# ---------------------------------------------------------------------------
# Routes: key → (EN path, AZ path). Order = sitemap order.
# ---------------------------------------------------------------------------
ROUTES = {
    "home": ("/", "/az/"),
    "menu": ("/menu/", "/az/menyu/"),
    "karahi": ("/karahi/", "/az/karahi/"),
    "biryani": ("/biryani/", "/az/biryani/"),
    "bbq": ("/bbq-tandoori/", "/az/bbq-tandir/"),
    "halal": ("/halal/", "/az/halal/"),
    "about": ("/about/", "/az/haqqimizda/"),
    "contact": ("/contact/", "/az/elaqe/"),
    "blog": ("/blog/", "/az/blog/"),
    "privacy": ("/privacy-policy/", "/az/privacy-policy/"),
    "terms": ("/terms/", "/az/terms/"),
}
for post in blog_posts.POSTS:
    ROUTES["post-" + post["key"]] = (post["en"]["path"], post["az"]["path"])


def enabled(key):
    if key in ("halal", "post-halal"):
        return HALAL
    return True


def path(key, lang):
    return ROUTES[key][0 if lang == "en" else 1]


def url(key, lang):
    return SITE + path(key, lang)


# ---------------------------------------------------------------------------
# UI strings. AZ strings: draft — must be reviewed by a native speaker (§6).
# ---------------------------------------------------------------------------
T = {
    "en": {
        "skip": "Skip to content",
        "home": "Home", "menu": "Menu", "karahi": "Karahi", "biryani": "Biryani",
        "bbq": "BBQ & Tandoori", "halal": "Halal", "about": "About", "contact": "Contact",
        "blog": "Blog", "privacy": "Privacy policy", "terms": "Terms",
        "call": "Call", "call_now": "Call now", "whatsapp": "WhatsApp",
        "lang_label": "Language: choose English or Azerbaijani",
        "nav_label": "Main navigation",
        "address": "Address", "phone": "Phone", "hours": "Opening hours",
        "hours_tbc": "coming soon — please call before you visit.",
        "directions": "Get directions",
        "view_menu": "View full menu",
        "download_pdf": "Download the PDF menu",
        "prices_note": "All prices are in Azerbaijani Manat (₼).",
        "medium": "Medium", "large": "Large", "half": "Half", "full": "Full",
        "dish": "Dish",
        "sizes_note": "Signature karahi is served in two sizes, Medium and Large. Please ask our team about the portion size when you order.",
        "halal_line": "100% Halal — no alcohol, no pork.",
        "footer_explore": "Explore", "footer_visit": "Visit us",
        "order_wolt": "Order on Wolt", "order_bolt": "Order on Bolt Food",
        "rights": "All rights reserved.",
        "faq": "Frequently asked questions",
        "items": "items",
        "breadcrumb": "Breadcrumb",
        "menu_sections": "Menu sections",
        "read_more": "Read more",
        "opens_maps": "opens Google Maps",
        "map_title": "Map: Butt Karahi, 156 Lev Tolstoy Street, Baku",
        "logo_alt": "Butt Karahi logo — Pakistani, Indian & Arabic food",
    },
    "az": {
        "skip": "Məzmuna keç",
        "home": "Əsas səhifə", "menu": "Menyu", "karahi": "Karahi", "biryani": "Biryani",
        "bbq": "BBQ və Tandir", "halal": "Halal", "about": "Haqqımızda", "contact": "Əlaqə",
        "blog": "Bloq", "privacy": "Məxfilik siyasəti", "terms": "İstifadə şərtləri",
        "call": "Zəng et", "call_now": "İndi zəng edin", "whatsapp": "WhatsApp",
        "lang_label": "Dil: ingilis və ya Azərbaycan dilini seçin",
        "nav_label": "Əsas naviqasiya",
        "address": "Ünvan", "phone": "Telefon", "hours": "İş saatları",
        "hours_tbc": "tezliklə elan olunacaq — gəlməzdən əvvəl zəng edin.",
        "directions": "Marşrutu göstər",
        "view_menu": "Tam menyuya baxın",
        "download_pdf": "PDF menyunu yükləyin",
        "prices_note": "Bütün qiymətlər Azərbaycan manatı (₼) ilədir.",
        "medium": "Orta", "large": "Böyük", "half": "Yarım", "full": "Tam",
        "dish": "Yemək",
        "sizes_note": "İmza karahi iki ölçüdə təqdim olunur: Orta və Böyük. Sifariş zamanı porsiyanın ölçüsünü komandamızdan soruşun.",
        "halal_line": "100% Halal — spirtli içki və donuz əti yoxdur.",
        "footer_explore": "Səhifələr", "footer_visit": "Bizi ziyarət edin",
        "order_wolt": "Wolt ilə sifariş", "order_bolt": "Bolt Food ilə sifariş",
        "rights": "Bütün hüquqlar qorunur.",
        "faq": "Tez-tez verilən suallar",
        "items": "yemək",
        "breadcrumb": "Naviqasiya zənciri",
        "menu_sections": "Menyu bölmələri",
        "read_more": "Ardını oxuyun",
        "opens_maps": "Google Maps-də açılır",
        "map_title": "Xəritə: Butt Karahi, 156 Lev Tolstoy Street, Bakı",
        "logo_alt": "Butt Karahi loqosu — Pakistan, Hindistan və Ərəb mətbəxi",
    },
}

ICONS = {
    "phone": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "pin": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
    "clock": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.4 3.5 2.1-.8 1.3L11 13V7h2z"/></svg>',
    "wa": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 .9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>',
    "leaf": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21c0-9 6-15 16-16-1 10-7 16-16 16zm0 0 8-8"/></svg>',
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def money(n):
    return f"{n} ₼"


def price_text(item, lang):
    p = item["price"]
    t = T[lang]
    if isinstance(p, tuple):
        return f'{t["medium"]} {money(p[0])} • {t["large"]} {money(p[1])}'
    if isinstance(p, dict):
        return f'{t["half"]} {money(p["half"])} • {t["full"]} {money(p["full"])}'
    return money(p)


def from_price(item):
    p = item["price"]
    if isinstance(p, tuple):
        return p[0]
    if isinstance(p, dict):
        return p["half"]
    return p


def dish_label(item, lang):
    sub = item.get("az") if lang == "az" else None
    name = e(item["name"])
    return f'{name}<small lang="az">{e(sub)}</small>' if sub else name


def link(key, lang, text=None, cls=None):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{path(key, lang)}"{c}>{e(text or T[lang][key])}</a>'


def call_btn(lang, cls="btn"):
    return f'<a class="{cls}" href="{TEL}">{ICONS["phone"]}{T[lang]["call"]} {e(PHONE)}</a>'


def wa_btn(lang, cls="btn green"):
    if not WA:
        return ""
    return f'<a class="{cls}" href="{WA_URL}" rel="noopener">{ICONS["wa"]}{T[lang]["whatsapp"]}</a>'


def order_buttons(lang, extra_cls="btn outline"):
    out = [call_btn(lang, "btn green" if not WA else "btn"), wa_btn(lang)]
    if PENDING["wolt_url"]:
        out.append(f'<a class="{extra_cls}" href="{e(PENDING["wolt_url"])}" rel="noopener">{T[lang]["order_wolt"]}</a>')
    if PENDING["bolt_url"]:
        out.append(f'<a class="{extra_cls}" href="{e(PENDING["bolt_url"])}" rel="noopener">{T[lang]["order_bolt"]}</a>')
    return '<div class="btns">' + "".join(o for o in out if o) + "</div>"


def hours_text(lang):
    if PENDING["hours_display"]:
        return e(PENDING["hours_display"][lang])
    return T[lang]["hours_tbc"]


def dish_list(items, lang):
    rows = []
    for it in items:
        rows.append(
            f'<li class="dish"><span class="dish-name">{dish_label(it, lang)}</span>'
            f'<span class="lead-dots" aria-hidden="true"></span>'
            f'<span class="price">{price_text(it, lang)}</span></li>'
        )
    return '<ul class="dishes">' + "".join(rows) + "</ul>"


def size_table(items, lang):
    t = T[lang]
    rows = []
    for it in items:
        p = it["price"]
        if isinstance(p, tuple):
            m, l = money(p[0]), money(p[1])
        else:
            m, l = money(p), '<span class="dash" aria-label="—">—</span>'
        rows.append(
            f'<tr><th scope="row">{dish_label(it, lang)}</th>'
            f'<td class="num price">{m}</td><td class="num price">{l}</td></tr>'
        )
    return (
        f'<table class="size-table"><thead><tr><th scope="col">{t["dish"]}</th>'
        f'<th scope="col" class="num">{t["medium"]}</th><th scope="col" class="num">{t["large"]}</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>'
    )


def menu_section_html(sec, lang, heading="h2", show_count=True):
    t = T[lang]
    count = f' <span class="count">{len(sec["items"])} {t["items"]}</span>' if show_count else ""
    body = size_table(sec["items"], lang) if sec.get("sizes") else dish_list(sec["items"], lang)
    note = f'<p class="note" style="margin-top:14px">{t["sizes_note"]}</p>' if sec.get("sizes") else ""
    return (
        f'<section class="menu-sec" id="{sec["id"]}" aria-labelledby="h-{sec["id"]}">'
        f'<{heading} id="h-{sec["id"]}">{e(sec[lang])}{count}</{heading}>{body}{note}</section>'
    )


def faq_html(faqs, lang):
    items = "".join(
        f"<details><summary>{e(q)}</summary><div><p>{a}</p></div></details>" for q, a in faqs
    )
    return f'<section class="sec alt faq"><div class="wrap prose"><h2>{T[lang]["faq"]}</h2>{items}</div></section>'


def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------
def org_ref():
    return {"@id": SITE + "/#restaurant"}


def restaurant_schema(lang):
    s = {
        "@context": "https://schema.org",
        "@type": "Restaurant",
        "@id": SITE + "/#restaurant",
        "name": BUSINESS["name"],
        "url": SITE + "/",
        "logo": SITE + "/assets/img/logo-512.png",
        "image": SITE + "/assets/img/og-image.jpg",
        "servesCuisine": BUSINESS["cuisines"],
        "priceRange": BUSINESS["price_range"],
        "currenciesAccepted": "AZN",
        "telephone": BUSINESS["phone_e164"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BUSINESS["street"],
            "addressLocality": BUSINESS["city"],
            "postalCode": BUSINESS["postal_code"],
            "addressCountry": BUSINESS["country_code"],
        },
        "hasMenu": url("menu", lang),
        "inLanguage": lang,
    }
    if PENDING["geo"]:
        s["geo"] = {"@type": "GeoCoordinates", "latitude": PENDING["geo"][0], "longitude": PENDING["geo"][1]}
    if PENDING["hours"]:
        s["openingHours"] = [f"{d} {o}-{c}" for d, o, c in PENDING["hours"]]
    if PENDING["accepts_reservations"] is not None:
        s["acceptsReservations"] = "True" if PENDING["accepts_reservations"] else "False"
    same = [u for u in (PENDING["instagram_url"], PENDING["facebook_url"], PENDING["wolt_url"], PENDING["bolt_url"]) if u]
    if same:
        s["sameAs"] = same
    return s


def offers_for(item, lang):
    p = item["price"]
    t = T[lang]
    if isinstance(p, tuple):
        return [
            {"@type": "Offer", "name": t["medium"], "price": str(p[0]), "priceCurrency": "AZN"},
            {"@type": "Offer", "name": t["large"], "price": str(p[1]), "priceCurrency": "AZN"},
        ]
    if isinstance(p, dict):
        return [
            {"@type": "Offer", "name": t["half"], "price": str(p["half"]), "priceCurrency": "AZN"},
            {"@type": "Offer", "name": t["full"], "price": str(p["full"]), "priceCurrency": "AZN"},
        ]
    return {"@type": "Offer", "price": str(p), "priceCurrency": "AZN"}


def menu_schema(lang):
    return {
        "@context": "https://schema.org",
        "@type": "Menu",
        "@id": url("menu", lang) + "#menu",
        "name": f'{BUSINESS["name"]} — {T[lang]["menu"]}',
        "url": url("menu", lang),
        "inLanguage": lang,
        "hasMenuSection": [
            {
                "@type": "MenuSection",
                "name": sec[lang],
                "hasMenuItem": [
                    {"@type": "MenuItem", "name": it["name"], "offers": offers_for(it, lang)}
                    for it in sec["items"]
                ],
            }
            for sec in MENU
        ],
    }


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in faqs
        ],
    }


def breadcrumb_schema(trail):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + p}
            for i, (name, p) in enumerate(trail)
        ],
    }


def website_schema(lang):
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": SITE + "/#website",
        "name": BUSINESS["name"],
        "url": SITE + "/",
        "inLanguage": ["en", "az"],
        "publisher": org_ref(),
    }


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------
CSS = open(os.path.join(ASSETS, "site.css"), encoding="utf-8").read()
CSS = " ".join(line.strip() for line in CSS.splitlines() if line.strip())

NAV_KEYS = ["menu", "karahi", "biryani", "bbq", "halal", "about", "contact", "blog"]


def header(key, lang):
    t = T[lang]
    nav = "".join(
        f'<li><a href="{path(k, lang)}"{" aria-current=page" if k == key else ""}>{e(t[k])}</a></li>'
        for k in NAV_KEYS
        if enabled(k)
    )
    if key in ROUTES:
        en_href, az_href = path(key, "en"), path(key, "az")
    else:
        en_href, az_href = "/", "/az/"
    if lang == "en":
        sw = f'<span aria-current="true" lang="en">EN</span><a href="{az_href}" hreflang="az" lang="az" aria-label="Azərbaycan dili">AZ</a>'
    else:
        sw = f'<a href="{en_href}" hreflang="en" lang="en" aria-label="English">EN</a><span aria-current="true" lang="az">AZ</span>'
    return f"""<header class="site-header"><div class="wrap hdr">
<a class="brand" href="{path("home", lang)}" aria-label="{BUSINESS["name"]} — {t["home"]}"><img src="/assets/img/logo-96.webp" srcset="/assets/img/logo-96.webp 1x, /assets/img/logo-192.webp 2x" width="48" height="48" alt="" fetchpriority="high"><span>{BUSINESS["name"]}</span></a>
<nav class="nav" aria-label="{t["nav_label"]}"><ul>{nav}</ul></nav>
<div class="lang" role="group" aria-label="{t["lang_label"]}">{sw}</div>
<a class="call" href="{TEL}" aria-label="{t["call"]} {PHONE}">{ICONS["phone"]}<span class="num">{PHONE}</span></a>
</div></header>"""


def footer(lang):
    t = T[lang]
    links = "".join(
        f"<li>{link(k, lang)}</li>"
        for k in ["menu", "karahi", "biryani", "bbq", "halal", "about", "contact", "blog"]
        if enabled(k)
    )
    legal = f'<li>{link("privacy", lang)}</li><li>{link("terms", lang)}</li>'
    halal = f"<p>{t['halal_line']}</p>" if HALAL else ""
    order = []
    if WA:
        order.append(f'<li><a href="{WA_URL}" rel="noopener">WhatsApp</a></li>')
    if PENDING["wolt_url"]:
        order.append(f'<li><a href="{e(PENDING["wolt_url"])}" rel="noopener">Wolt</a></li>')
    if PENDING["bolt_url"]:
        order.append(f'<li><a href="{e(PENDING["bolt_url"])}" rel="noopener">Bolt Food</a></li>')
    social = []
    if PENDING["instagram_url"]:
        social.append(f'<li><a href="{e(PENDING["instagram_url"])}" rel="noopener">Instagram</a></li>')
    if PENDING["facebook_url"]:
        social.append(f'<li><a href="{e(PENDING["facebook_url"])}" rel="noopener">Facebook</a></li>')
    return f"""<footer class="site-footer"><div class="wrap">
<div class="ft">
<div class="ft-brand"><img src="/assets/img/logo-192.webp" width="96" height="96" alt="{t["logo_alt"]}" loading="lazy"><div class="name">{BUSINESS["name"]}</div><p>{BUSINESS["cuisine_line"]}</p>{halal}</div>
<div><h2>{t["footer_visit"]}</h2><ul>
<li>{e(BUSINESS["address_full"])}</li>
<li><a href="{TEL}">{e(PHONE)}</a></li>
{"".join(order)}
<li>{t["hours"]}: {hours_text(lang)}</li>
<li><a href="{DIRECTIONS}" rel="noopener">{t["directions"]}</a></li>
</ul></div>
<div><h2>{t["footer_explore"]}</h2><ul>{links}{legal}{"".join(social)}</ul></div>
</div>
<p class="copy">© {YEAR} {BUSINESS["name"]} · {BUSINESS["cuisine_line"]} · Baku. {t["rights"]}</p>
</div></footer>
<div class="actionbar"><a class="btn" href="{TEL}" aria-label="{t["call"]} {PHONE}">{ICONS["phone"]}{t["call"]}</a>{wa_btn(lang)}<a class="btn ghost" href="{path("menu", lang)}">{t["menu"]}</a></div>"""


def ga4():
    gid = PENDING["ga4_id"]
    if not gid:
        return ""
    return (
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
        f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}"
        f"gtag('js',new Date());gtag('config','{gid}');"
        "document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';"
        "var ev=h.indexOf('tel:')===0?'phone_click':h.indexOf('wa.me')>-1?'whatsapp_click':/wolt|bolt/.test(h)?'order_platform_click':/\\.pdf$/.test(h)?'menu_pdf_download':null;"
        "if(ev)gtag('event',ev,{link_url:h});});</script>"
    )


def page(key, lang, title, desc, h_body, schemas=(), og_type="website", noindex=False):
    t = T[lang]
    alts = ""
    canonical = ""
    if key in ROUTES:
        canonical = f'<link rel="canonical" href="{url(key, lang)}">'
        alts = (
            f'<link rel="alternate" hreflang="en" href="{url(key, "en")}">'
            f'<link rel="alternate" hreflang="az" href="{url(key, "az")}">'
            f'<link rel="alternate" hreflang="x-default" href="{url(key, "en")}">'
        )
    og_url = url(key, lang) if key in ROUTES else SITE + "/"
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    ld = "".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>'
        for s in schemas
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
{canonical}{alts}
<meta name="theme-color" content="#161210">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BUSINESS["name"]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{og_url}">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t["logo_alt"]}">
<meta property="og:locale" content="{"en_GB" if lang == "en" else "az_AZ"}">
<meta property="og:locale:alternate" content="{"az_AZ" if lang == "en" else "en_GB"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/og-image.jpg">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/playfair-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
{ld}{ga4()}
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
{header(key, lang)}
<main id="main">
{h_body}
</main>
{footer(lang)}
</body>
</html>
"""


def page_hero(key, lang, h1, intro, trail):
    t = T[lang]
    crumbs = "".join(
        f'<li><a href="{p}">{e(n)}</a></li>' if i < len(trail) - 1 else f'<li aria-current="page">{e(n)}</li>'
        for i, (n, p) in enumerate(trail)
    )
    return (
        f'<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="{t["breadcrumb"]}"><ol>{crumbs}</ol></nav>'
        f"<h1>{h1}</h1>{f'<p>{intro}</p>' if intro else ''}</div></section>"
    )


def trail_for(key, lang, extra=None):
    t = T[lang]
    trail = [(t["home"], path("home", lang))]
    if key.startswith("post-"):
        trail.append((t["blog"], path("blog", lang)))
        trail.append((extra, path(key, lang)))
    elif key != "home":
        trail.append((extra or t[key], path(key, lang)))
    return trail


# ---------------------------------------------------------------------------
# Page content
# ---------------------------------------------------------------------------
def p(name):
    return money(from_price(find_item(name)))


def sz(name):
    m, l = find_item(name)["price"]
    return f"{money(m)} / {money(l)}"


def half_full():
    tc = find_item("Tandoori Chicken")["price"]
    return f"{money(tc['half'])} / {money(tc['full'])}"


def home(lang):
    t = T[lang]
    halal_meta = " 100% halal." if HALAL else ""
    if lang == "en":
        title = "Butt Karahi Baku | Pakistani, Indian & Arabic Restaurant"
        desc = (f"Pakistani, Indian & Arabic food in the heart of Baku. Chicken & mutton karahi, biryani, BBQ and chai.{halal_meta} "
                f"Call {PHONE}.")
        h1 = "Butt Karahi — Pakistani, Indian &amp; Arabic Restaurant in Baku"
        lead = "Karahi, curries, BBQ, biryani, fresh naan and chai — 129 dishes on one menu, priced in manat, on Nizami Street in central Baku."
        sig_h, sig_p = "Signature dishes", "A few of the dishes we are named for. Every price is the same as on our printed menu."
        why_h = "Why Butt Karahi"
        why = [
            ("Karahi is our name", f"Eight karahi dishes — chicken, mutton and beef — with Medium and Large sizes. Chicken Karahi from {p('Chicken Karahi')}."),
            ("Three cuisines, one menu", "Pakistani, Indian and Arabic food: karahi, curries, nihari, BBQ & tandoori, biryani, vegetarian dishes, Indo-Chinese, breads, desserts, lassi and chai."),
            ("Clear prices in manat", "All 129 dishes are on this website with their prices in Azerbaijani manat (₼) — the same prices as our printed menu."),
        ]
        if HALAL:
            why.append(("100% halal", "All meat is halal. No alcohol, no pork."))
        loc_h = "Find us on Nizami Street"
        order_h, order_p = "Order or book a table", "Call us to order or to ask about a table."
    else:
        title = "Butt Karahi Bakı | Pakistan, Hindistan və Ərəb Restoranı"
        desc = (f"Bakının mərkəzində Pakistan, Hindistan və Ərəb mətbəxi. Toyuq və quzu karahi, biryani, BBQ və çay.{halal_meta} "
                f"Zəng edin: {PHONE}.")
        h1 = "Butt Karahi — Bakıda Pakistan, Hindistan və Ərəb Restoranı"
        lead = "Karahi, kari, BBQ, biryani, təzə naan və çay — bir menyuda 129 yemək, qiymətlər manatla, Bakının mərkəzində, Nizami küçəsində."
        sig_h, sig_p = "İmza yeməklərimiz", "Adımızı daşıyan yeməklərdən bəziləri. Bütün qiymətlər çap olunmuş menyumuzla eynidir."
        why_h = "Niyə Butt Karahi"
        why = [
            ("Karahi bizim adımızdır", f"Səkkiz karahi yeməyi — toyuq, quzu və mal əti — Orta və Böyük ölçülərdə. Toyuq Karahi {p('Chicken Karahi')}-dan."),
            ("Üç mətbəx, bir menyu", "Pakistan, Hindistan və Ərəb mətbəxi: karahi, kari, nihari, BBQ və tandir, biryani, vegetarian yeməklər, Hind-Çin mətbəxi, çörəklər, desertlər, lassi və çay."),
            ("Manatla aydın qiymətlər", "129 yeməyin hamısı qiymətləri ilə birlikdə bu saytdadır — Azərbaycan manatı (₼) ilə, çap olunmuş menyumuzla eyni qiymətlər."),
        ]
        if HALAL:
            why.append(("100% halal", "Bütün ətlər halaldır. Spirtli içki və donuz əti yoxdur."))
        loc_h = "Bizi Nizami küçəsində tapın"
        order_h, order_p = "Sifariş və ya masa", "Sifariş vermək və ya masa barədə soruşmaq üçün bizə zəng edin."

    sig_cards = []
    for name in SIGNATURES:
        it = find_item(name)
        sub = it.get("az") if lang == "az" else None
        sig_cards.append(
            f'<div class="card sig"><div><div class="dish-name">{e(name)}</div>'
            f'{f"<div class=sub lang=az>{e(sub)}</div>" if sub else ""}</div>'
            f'<div class="price">{price_text(it, lang)}</div></div>'
        )
    why_cards = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{b}</p></div>' for a, b in why)
    halal_fact = f'<li>{ICONS["leaf"]}<span>{t["halal_line"]}</span></li>' if HALAL else ""

    body = f"""<section class="hero"><div class="wrap">
<img class="hero-logo" src="/assets/img/logo-440.webp" srcset="/assets/img/logo-440.webp 1x, /assets/img/logo-680.webp 2x" width="340" height="340" alt="{t["logo_alt"]}" fetchpriority="high">
<div>
<p class="eyebrow">{BUSINESS["cuisine_line"]}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<ul class="hero-facts">
<li>{ICONS["pin"]}<span>{e(BUSINESS["address_full"])}</span></li>
<li>{ICONS["phone"]}<a href="{TEL}">{e(PHONE)}</a></li>
<li>{ICONS["clock"]}<span>{t["hours"]}: {hours_text(lang)}</span></li>
{halal_fact}
</ul>
<div class="btns"><a class="btn" href="{path("menu", lang)}">{t["view_menu"]}</a>{call_btn(lang, "btn ghost")}{wa_btn(lang, "btn ghost")}</div>
</div></div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><hr class="rule"><h2>{sig_h}</h2><p>{sig_p}</p></div>
<div class="grid three">{"".join(sig_cards)}</div>
<p style="margin-top:22px"><a class="btn outline" href="{path("menu", lang)}">{t["view_menu"]}</a> &nbsp; <a href="{path("karahi", lang)}">{t["karahi"]} →</a></p>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="sec-head"><hr class="rule"><h2>{why_h}</h2></div>
<div class="grid {"two" if len(why) == 4 else "three"}">{why_cards}</div>
</div></section>

<section class="sec dark"><div class="wrap grid two">
<div><hr class="rule"><h2>{loc_h}</h2>
<ul class="hero-facts">
<li>{ICONS["pin"]}<span>{e(BUSINESS["address_full"])}</span></li>
<li>{ICONS["phone"]}<a href="{TEL}">{e(PHONE)}</a></li>
<li>{ICONS["clock"]}<span>{t["hours"]}: {hours_text(lang)}</span></li>
</ul>
<div class="btns"><a class="btn" href="{DIRECTIONS}" rel="noopener">{t["directions"]}</a><a class="btn ghost" href="{path("contact", lang)}">{t["contact"]}</a></div>
</div>
<div><hr class="rule"><h2>{order_h}</h2><p>{order_p}</p>{order_buttons(lang)}</div>
</div></section>"""
    schemas = [website_schema(lang), restaurant_schema(lang)]
    return title, desc, body, schemas


def menu_page(lang):
    t = T[lang]
    if lang == "en":
        title = "Menu with Prices | Butt Karahi Baku — Karahi, Biryani, BBQ"
        desc = ("Full menu with prices in manat: signature karahi, curries, nihari, BBQ, biryani, vegetarian, "
                "breads, desserts, lassi & chai. Butt Karahi, Nizami Street, Baku.")
        h1 = "Our Menu — Prices in Azerbaijani Manat (₼)"
        intro = f"129 dishes in 14 sections, the same as our printed menu. {t['prices_note']}"
    else:
        title = "Menyu və Qiymətlər | Butt Karahi Bakı"
        desc = ("Qiymətləri manatla tam menyu: imza karahi, kari, nihari, BBQ, biryani, vegetarian yeməklər, "
                "çörəklər, desertlər, lassi və çay. Butt Karahi, Nizami küçəsi, Bakı.")
        h1 = "Menyumuz — Qiymətlər Azərbaycan Manatı (₼) ilə"
        intro = f"14 bölmədə 129 yemək — çap olunmuş menyumuzla eyni. {t['prices_note']}"
    chips = "".join(f'<li><a href="#{s["id"]}">{e(s[lang])}</a></li>' for s in MENU)
    sections = "".join(menu_section_html(s, lang) for s in MENU)
    body = (
        page_hero("menu", lang, h1, intro, trail_for("menu", lang))
        + f'<nav class="menu-nav" aria-label="{t["menu_sections"]}"><ul>{chips}</ul></nav>'
        + f'<div class="wrap">{sections}'
        + f'<section class="sec"><p class="note">{t["prices_note"]}</p>'
        + f'<div class="btns"><a class="btn green" href="{PDF_PATH}" download>{t["download_pdf"]} (PDF, 2 MB)</a>{call_btn(lang, "btn outline")}</div>'
        + (order_buttons(lang) if (PENDING["wolt_url"] or PENDING["bolt_url"]) else "")
        + "</section></div>"
    )
    schemas = [menu_schema(lang), breadcrumb_schema(trail_for("menu", lang))]
    return title, desc, body, schemas


def karahi_page(lang):
    t = T[lang]
    sec = section("signature-karahi")
    halal = " 100% halal." if HALAL else ""
    if lang == "en":
        title = "Chicken & Mutton Karahi in Baku | Butt Karahi"
        desc = (f"Desi karahi in Baku — chicken karahi from {p('Chicken Karahi')}, mutton karahi from {p('Mutton Karahi')} "
                f"(medium/large). Cooked fresh in the karahi.{halal} Butt Karahi, Nizami Street.")
        h1 = "Karahi in Baku — Chicken &amp; Mutton Karahi, Cooked Fresh"
        intro = "The dish we are named after: eight karahi dishes, in Medium and Large."
        what_h = "What is karahi?"
        what = ("<p>A karahi is a deep, round, two-handled pan — and the name of the dish cooked in it. Meat is cooked over high heat "
                "with tomato, ginger, garlic, green chilli and spices until the sauce is thick and clings to the meat, and it comes to the table "
                "in the same pan. It is one of the best-known dishes of Pakistani cooking, eaten with fresh naan or roti.</p>")
        list_h = "Our karahi menu"
        how_h = "How to order"
        how = (f"<p>Eat in at {e(BUSINESS['address_full'])}, or call us on <a href=\"{TEL}\">{e(PHONE)}</a> to order.</p>")
        more_h = "Goes well with"
        more = (f"<p>Breads from {p('Naan')} — <a href=\"{path('menu', lang)}#breads\">naan, roti &amp; paratha</a>; "
                f"<a href=\"{path('menu', lang)}#salads-raita\">raita &amp; salads</a> from {p('Zeera Raita')}; "
                f"or a <a href=\"{path('biryani', lang)}\">biryani</a>. See also our <a href=\"{path('bbq', lang)}\">BBQ &amp; tandoori</a>.</p>")
        faqs = [
            ("How much is chicken karahi at Butt Karahi?",
             f"Chicken Karahi is {sz('Chicken Karahi')} (Medium / Large). "
             f"Desi Chicken Karahi is {sz('Desi Chicken Karahi')}, Chicken Chilli Karahi {sz('Chicken Chilli Karahi')}, and Chicken Tomato Karahi {p('Chicken Tomato Karahi')}."),
            ("How much is mutton karahi?",
             f"Mutton Karahi is {sz('Mutton Karahi')} (Medium / Large); Mutton Chilli Karahi {sz('Mutton Chilli Karahi')}; Mutton Tomato Karahi {sz('Mutton Tomato Karahi')}. Beef Karahi is {p('Beef Karahi')}."),
            ("What is the difference between Medium and Large?",
             "They are two portion sizes of the same dish. Please ask our team about the portion size when you order."),
            ("How can I order karahi?",
             f"Visit us at {e(BUSINESS['address_full'])} or call {e(PHONE)}."),
        ]
        if HALAL:
            faqs.append(("Is the karahi halal?", "Yes. All meat at Butt Karahi is halal, and we serve no alcohol and no pork."))
    else:
        title = "Bakıda Karahi | Toyuq və Quzu Karahi — Butt Karahi"
        desc = (f"Bakıda desi karahi — toyuq karahi {p('Chicken Karahi')}-dan, quzu karahi {p('Mutton Karahi')}-dan "
                f"(orta/böyük). Karahidə təzə bişirilir.{halal} Butt Karahi, Nizami küçəsi.")
        h1 = "Bakıda Karahi — Toyuq və Quzu Karahi, Təzə Bişirilir"
        intro = "Adımızı daşıyan yemək: Orta və Böyük ölçüdə səkkiz karahi yeməyi."
        what_h = "Karahi nədir?"
        what = ("<p>Karahi — dərin, dairəvi, iki qulplu qazandır və həm də bu qazanda bişirilən yeməyin adıdır. Ət yüksək odda pomidor, "
                "zəncəfil, sarımsaq, yaşıl bibər və ədviyyatlarla sous qatılaşıb ətə hopana qədər bişirilir və süfrəyə elə həmin qazanda gəlir. "
                "Bu, Pakistan mətbəxinin ən tanınmış yeməklərindən biridir və təzə naan və ya roti ilə yeyilir.</p>")
        list_h = "Karahi menyumuz"
        how_h = "Necə sifariş etmək olar"
        how = f"<p>Bizə gəlin — {e(BUSINESS['address_full'])} — və ya sifariş üçün zəng edin: <a href=\"{TEL}\">{e(PHONE)}</a>.</p>"
        more_h = "Yanında nə yaxşı gedir"
        more = (f"<p>Çörəklər {p('Naan')}-dan — <a href=\"{path('menu', lang)}#breads\">naan, roti və paratha</a>; "
                f"<a href=\"{path('menu', lang)}#salads-raita\">raita və salatlar</a> {p('Zeera Raita')}-dan; "
                f"və ya <a href=\"{path('biryani', lang)}\">biryani</a>. Həmçinin baxın: <a href=\"{path('bbq', lang)}\">BBQ və tandir</a>.</p>")
        faqs = [
            ("Butt Karahi-də toyuq karahi neçəyədir?",
             f"Toyuq Karahi (Chicken Karahi) — {sz('Chicken Karahi')} (Orta / Böyük). Desi Chicken Karahi — {sz('Desi Chicken Karahi')}, "
             f"Chicken Chilli Karahi — {sz('Chicken Chilli Karahi')}, Chicken Tomato Karahi — {p('Chicken Tomato Karahi')}."),
            ("Quzu karahi neçəyədir?",
             f"Quzu Karahi (Mutton Karahi) — {sz('Mutton Karahi')} (Orta / Böyük); Mutton Chilli Karahi — {sz('Mutton Chilli Karahi')}; Mutton Tomato Karahi — {sz('Mutton Tomato Karahi')}. Beef Karahi — {p('Beef Karahi')}."),
            ("Orta və Böyük arasında fərq nədir?",
             "Bunlar eyni yeməyin iki porsiya ölçüsüdür. Sifariş zamanı porsiyanın ölçüsünü komandamızdan soruşun."),
            ("Karahini necə sifariş edə bilərəm?",
             f"Bizə gəlin — {e(BUSINESS['address_full'])} — və ya zəng edin: {e(PHONE)}."),
        ]
        if HALAL:
            faqs.append(("Karahi halaldırmı?", "Bəli. Butt Karahi-də bütün ətlər halaldır; spirtli içki və donuz əti təqdim etmirik."))
    halal_p = f'<p class="note">{t["halal_line"]} <a href="{path("halal", lang)}">{t["halal"]} →</a></p>' if HALAL else ""
    body = (
        page_hero("karahi", lang, h1, intro, trail_for("karahi", lang))
        + f'<section class="sec"><div class="wrap prose"><h2>{what_h}</h2>{what}</div>'
        + f'<div class="wrap" style="margin-top:20px"><h2>{list_h}</h2>{size_table(sec["items"], lang)}'
        + f'<p class="note" style="margin-top:14px">{t["sizes_note"]} {t["prices_note"]}</p>{halal_p}</div>'
        + f'<div class="wrap prose" style="margin-top:28px"><h2>{how_h}</h2>{how}{order_buttons(lang)}'
        + f"<h2>{more_h}</h2>{more}</div></section>"
        + faq_html(faqs, lang)
    )
    schemas = [faq_schema(faqs), breadcrumb_schema(trail_for("karahi", lang))]
    return title, desc, body, schemas


def biryani_page(lang):
    t = T[lang]
    sec = section("rice-biryani")
    if lang == "en":
        title = "Chicken & Mutton Biryani in Baku | Butt Karahi"
        desc = (f"Chicken biryani {p('Chicken Biryani')}, mutton biryani {p('Mutton Biryani')}, prawn, fish, beef and vegetable biryani, "
                f"mutton pulao and fried rice. Prices in manat. Butt Karahi, Baku.")
        h1 = "Biryani &amp; Rice"
        intro = f"Seven biryanis, mutton pulao, fried rice and plain rice — 17 dishes. Chicken Biryani {p('Chicken Biryani')}."
        faqs = [
            ("How much is chicken biryani?",
             f"Chicken Biryani is {p('Chicken Biryani')} and Chicken Tikka Biryani is {p('Chicken Tikka Biryani')}. Mutton and beef biryani are {p('Mutton Biryani')} each, fish biryani {p('Fish Biryani')} and prawn biryani {p('Prawn Biryani')}."),
            ("Do you have a vegetarian biryani?",
             f"Yes — Vegetable Biryani is {p('Vegetable Biryani')}. Our <a href=\"{path('menu', lang)}#vegetarian\">vegetarian, dal &amp; paneer</a> section has 13 more meat-free dishes."),
            ("What is the difference between biryani and pulao?",
             "In a biryani, rice and a spiced meat masala are layered and steamed together. A pulao is milder: the rice is cooked in the meat's own stock. We serve both — Mutton Pulao is "
             f"{p('Mutton Pulao')}."),
            ("What goes well with biryani?",
             f"Raita (Zeera Raita or Mint Raita, {p('Mint Raita')}) and a salad such as Kachumber Salad ({p('Kachumber Salad')})."),
        ]
    else:
        title = "Bakıda Toyuqlu və Quzu Biryani | Butt Karahi"
        desc = (f"Toyuqlu biryani {p('Chicken Biryani')}, quzu biryani {p('Mutton Biryani')}, krevet, balıq, mal əti və tərəvəz biryanisi, "
                f"plov və qızardılmış düyü. Butt Karahi, Bakı.")
        h1 = "Biryani və Düyü"
        intro = f"Yeddi növ biryani, quzu plovu, qızardılmış və sadə düyü — 17 yemək. Toyuqlu Biryani {p('Chicken Biryani')}."
        faqs = [
            ("Toyuqlu biryani neçəyədir?",
             f"Toyuqlu Biryani (Chicken Biryani) — {p('Chicken Biryani')}, Chicken Tikka Biryani — {p('Chicken Tikka Biryani')}. Quzu və mal əti biryanisi — hər biri {p('Mutton Biryani')}, balıq biryanisi — {p('Fish Biryani')}, krevet biryanisi — {p('Prawn Biryani')}."),
            ("Vegetarian biryani varmı?",
             f"Bəli — Vegetable Biryani {p('Vegetable Biryani')}. <a href=\"{path('menu', lang)}#vegetarian\">Vegetarian, dal və paneer</a> bölməmizdə daha 13 ətsiz yemək var."),
            ("Biryani ilə plov arasında fərq nədir?",
             f"Biryanidə düyü və ədviyyatlı ət masalası qat-qat düzülür və birlikdə dəmə qoyulur. Plov daha yumşaq dadlıdır: düyü ətin öz bulyonunda bişirilir. Hər ikisini təqdim edirik — Mutton Pulao {p('Mutton Pulao')}."),
            ("Biryani ilə nə yaxşı gedir?",
             f"Raita (Zeera Raita və ya Mint Raita, {p('Mint Raita')}) və Kachumber Salad ({p('Kachumber Salad')}) kimi salat."),
        ]
    body = (
        page_hero("biryani", lang, h1, intro, trail_for("biryani", lang))
        + f'<div class="wrap">{menu_section_html(sec, lang)}'
        + f'<section class="sec"><p class="note">{t["prices_note"]}</p>{order_buttons(lang)}'
        + f'<p style="margin-top:18px"><a href="{path("karahi", lang)}">{t["karahi"]} →</a> &nbsp; <a href="{path("bbq", lang)}">{t["bbq"]} →</a> &nbsp; <a href="{path("menu", lang)}">{t["view_menu"]} →</a></p></section></div>'
        + faq_html(faqs, lang)
    )
    return title, desc, body, [faq_schema(faqs), breadcrumb_schema(trail_for("biryani", lang))]


def bbq_page(lang):
    t = T[lang]
    sec = section("bbq-tandoori")
    tc = find_item("Tandoori Chicken")["price"]
    if lang == "en":
        title = "BBQ & Tandoori in Baku | Butt Karahi — Tikka, Kebab"
        desc = (f"Chicken tikka boti {p('Chicken Tikka Boti')}, malai boti, kebab mix, tandoori prawns and tandoori chicken "
                f"(half / full {half_full()}). Butt Karahi, Nizami Street, Baku.")
        h1 = "BBQ &amp; Tandoori"
        intro = f"Tikka, boti, kebab, tandoori chicken and prawns — 7 dishes. Tandoori Chicken: {price_text(find_item('Tandoori Chicken'), lang)}."
        faqs = [
            ("How much is tandoori chicken?",
             f"Tandoori Chicken is {money(tc['half'])} for a half and {money(tc['full'])} for a full chicken."),
            ("Do you have BBQ seafood?",
             f"Yes — Tandoori Prawns ({p('Tandoori Prawns')}) and Fish Fry ({p('Fish Fry')})."),
            ("What goes well with BBQ?",
             f"Fresh naan (Garlic Naan {p('Garlic Naan')}, Butter Naan {p('Butter Naan')}), Mint Raita ({p('Mint Raita')}) and Onion Salad ({p('Onion Salad')})."),
        ]
    else:
        title = "Bakıda BBQ və Tandir | Butt Karahi — Tikka, Kabab, Tandoori"
        desc = (f"Chicken tikka boti {p('Chicken Tikka Boti')}, malai boti, kabab assorti, tandoori krevet və tandoori toyuq "
                f"(yarım / tam {half_full()}). Butt Karahi, Nizami küçəsi, Bakı.")
        h1 = "BBQ və Tandir"
        intro = f"Tikka, boti, kabab, tandoori toyuq və krevet — 7 yemək. Tandoori Chicken: {price_text(find_item('Tandoori Chicken'), lang)}."
        faqs = [
            ("Tandoori toyuq neçəyədir?",
             f"Tandoori Chicken — yarım toyuq {money(tc['half'])}, tam toyuq {money(tc['full'])}."),
            ("Dəniz məhsullarından BBQ varmı?",
             f"Bəli — Tandoori Prawns ({p('Tandoori Prawns')}) və Fish Fry ({p('Fish Fry')})."),
            ("BBQ ilə nə yaxşı gedir?",
             f"Təzə naan (Sarımsaqlı Naan / Garlic Naan {p('Garlic Naan')}, Butter Naan {p('Butter Naan')}), Mint Raita ({p('Mint Raita')}) və Onion Salad ({p('Onion Salad')})."),
        ]
    body = (
        page_hero("bbq", lang, h1, intro, trail_for("bbq", lang))
        + f'<div class="wrap">{menu_section_html(sec, lang)}'
        + f'<section class="sec"><p class="note">{t["prices_note"]}</p>{order_buttons(lang)}'
        + f'<p style="margin-top:18px"><a href="{path("karahi", lang)}">{t["karahi"]} →</a> &nbsp; <a href="{path("biryani", lang)}">{t["biryani"]} →</a> &nbsp; <a href="{path("menu", lang)}">{t["view_menu"]} →</a></p></section></div>'
        + faq_html(faqs, lang)
    )
    return title, desc, body, [faq_schema(faqs), breadcrumb_schema(trail_for("bbq", lang))]


def halal_page(lang):
    cert = PENDING["halal_certificate_note"]
    if lang == "en":
        title = "100% Halal Restaurant in Baku | Butt Karahi"
        desc = f"Butt Karahi Baku serves 100% halal food — no alcohol, no pork. Pakistani, Indian & Arabic dishes on Nizami Street. Call {PHONE}."
        h1 = "100% Halal — No Alcohol, No Pork"
        body_txt = (
            "<p><strong>All meat is halal.</strong> We serve no alcohol and no pork.</p>"
            '<p lang="az"><strong>Bütün ətlər halaldır.</strong> Spirtli içki və donuz əti təqdim edilmir.</p>'
            + (f"<p>{e(cert)}</p>" if cert else "")
            + f'<p>See everything we serve on our <a href="{path("menu", lang)}">full menu</a>, or start with the <a href="{path("karahi", lang)}">karahi</a>.</p>'
        )
    else:
        title = "Bakıda 100% Halal Restoran | Butt Karahi"
        desc = "Butt Karahi Bakı 100% halal yeməklər təqdim edir — spirtli içki və donuz əti yoxdur. Nizami küçəsində Pakistan, Hindistan və Ərəb mətbəxi."
        h1 = "100% Halal — Spirtli İçki və Donuz Əti Yoxdur"
        body_txt = (
            "<p><strong>Bütün ətlər halaldır.</strong> Spirtli içki və donuz əti təqdim edilmir.</p>"
            '<p lang="en"><strong>All meat is halal.</strong> We serve no alcohol and no pork.</p>'
            + (f"<p>{e(cert)}</p>" if cert else "")
            + f'<p>Təqdim etdiyimiz hər şeyi <a href="{path("menu", lang)}">tam menyuda</a> görün və ya <a href="{path("karahi", lang)}">karahi</a> ilə başlayın.</p>'
        )
    body = page_hero("halal", lang, h1, "", trail_for("halal", lang)) + f'<section class="sec"><div class="wrap prose">{body_txt}{order_buttons(lang)}</div></section>'
    return title, desc, body, [breadcrumb_schema(trail_for("halal", lang))]


def about_page(lang):
    if lang == "en":
        title = "About Butt Karahi Baku | Pakistani, Indian & Arabic Food"
        desc = "Butt Karahi is a Pakistani, Indian & Arabic restaurant on Nizami Street, Baku, named after its speciality — the karahi. 129 dishes, prices in manat."
        h1 = "About Butt Karahi"
        txt = (
            "<p>Butt Karahi is a Pakistani, Indian and Arabic restaurant in central Baku, at "
            f"{e(BUSINESS['address_full'])}.</p>"
            "<h2>Named after the karahi</h2>"
            f"<p>Our name says what we are known for: <a href=\"{path('karahi', lang)}\">karahi</a> — chicken, mutton and beef, cooked in the "
            "two-handled pan of the same name and served in Medium and Large sizes.</p>"
            "<h2>The rest of the menu</h2>"
            f"<p>Next to the karahi, our <a href=\"{path('menu', lang)}\">menu</a> has curries, nihari &amp; paya, "
            f"<a href=\"{path('bbq', lang)}\">BBQ &amp; tandoori</a>, <a href=\"{path('biryani', lang)}\">biryani &amp; pulao</a>, "
            "vegetarian dal and paneer dishes, Indo-Chinese dishes, soups, salads, fresh naan, roti and paratha, desserts, lassi and chai — "
            "129 dishes, all priced in Azerbaijani manat.</p>"
            + ("<h2>Halal</h2><p>All meat is halal. No alcohol, no pork. "
               f"<a href=\"{path('halal', lang)}\">More about halal at Butt Karahi</a>.</p>" if HALAL else "")
            + f"<h2>Visit or call</h2><p>Find us on <a href=\"{path('contact', lang)}\">our contact page</a> or call <a href=\"{TEL}\">{e(PHONE)}</a>.</p>"
        )
    else:
        title = "Haqqımızda | Butt Karahi Bakı — Pakistan və Hindistan"
        desc = "Butt Karahi — Bakıda, Nizami küçəsində Pakistan, Hindistan və Ərəb restoranıdır; adını ixtisası olan karahidən alır. 129 yemək, qiymətlər manatla."
        h1 = "Butt Karahi Haqqında"
        txt = (
            "<p>Butt Karahi Bakının mərkəzində yerləşən Pakistan, Hindistan və Ərəb restoranıdır. Ünvan: "
            f"{e(BUSINESS['address_full'])}.</p>"
            "<h2>Adımızı karahidən almışıq</h2>"
            f"<p>Adımız nə ilə tanındığımızı deyir: <a href=\"{path('karahi', lang)}\">karahi</a> — eyni adlı iki qulplu qazanda bişirilən, "
            "Orta və Böyük ölçüdə təqdim olunan toyuq, quzu və mal əti yeməkləri.</p>"
            "<h2>Menyunun qalan hissəsi</h2>"
            f"<p>Karahidən əlavə <a href=\"{path('menu', lang)}\">menyumuzda</a> kari, nihari və paya, "
            f"<a href=\"{path('bbq', lang)}\">BBQ və tandir</a>, <a href=\"{path('biryani', lang)}\">biryani və plov</a>, "
            "vegetarian dal və paneer yeməkləri, Hind-Çin yeməkləri, şorbalar, salatlar, təzə naan, roti və paratha, desertlər, lassi və çay var — "
            "cəmi 129 yemək, bütün qiymətlər Azərbaycan manatı ilə.</p>"
            + ("<h2>Halal</h2><p>Bütün ətlər halaldır. Spirtli içki və donuz əti yoxdur. "
               f"<a href=\"{path('halal', lang)}\">Ətraflı</a>.</p>" if HALAL else "")
            + f"<h2>Gəlin və ya zəng edin</h2><p><a href=\"{path('contact', lang)}\">Əlaqə səhifəmizə</a> baxın və ya zəng edin: <a href=\"{TEL}\">{e(PHONE)}</a>.</p>"
        )
    body = page_hero("about", lang, h1, "", trail_for("about", lang)) + f'<section class="sec"><div class="wrap prose">{txt}</div></section>'
    return title, desc, body, [breadcrumb_schema(trail_for("about", lang))]


def contact_page(lang):
    t = T[lang]
    if lang == "en":
        title = "Contact & Location | Butt Karahi Baku — 156 Lev Tolstoy St"
        desc = f"Butt Karahi, 156 Lev Tolstoy Street, Nizami Street area, Baku 1005. Call {PHONE} to order or ask about a table. Map and directions."
        h1 = "Find Us — Nizami Street, Baku"
        intro = "Address, phone, directions and map."
    else:
        title = "Əlaqə və Ünvan | Butt Karahi Bakı — 156 Lev Tolstoy St"
        desc = f"Butt Karahi, 156 Lev Tolstoy Street, Nizami küçəsi ərazisi, Bakı 1005. Sifariş və ya masa üçün zəng edin: {PHONE}. Xəritə və marşrut."
        h1 = "Bizi Tapın — Nizami Küçəsi, Bakı"
        intro = "Ünvan, telefon, marşrut və xəritə."
    wa_li = (f'<li>{ICONS["wa"]}<div><strong>WhatsApp</strong><a href="{WA_URL}" rel="noopener">{e(PHONE)}</a></div></li>' if WA else "")
    body = (
        page_hero("contact", lang, h1, intro, trail_for("contact", lang))
        + f"""<section class="sec"><div class="wrap grid two">
<div>
<ul class="info">
<li>{ICONS["pin"]}<div><strong>{t["address"]}</strong>{e(BUSINESS["address_full"])}</div></li>
<li>{ICONS["phone"]}<div><strong>{t["phone"]}</strong><a href="{TEL}">{e(PHONE)}</a></div></li>
{wa_li}
<li>{ICONS["clock"]}<div><strong>{t["hours"]}</strong>{hours_text(lang)[:1].upper() + hours_text(lang)[1:]}</div></li>
</ul>
<div class="btns" style="margin-top:22px">{call_btn(lang, "btn green")}{wa_btn(lang, "btn")}<a class="btn outline" href="{DIRECTIONS}" rel="noopener">{t["directions"]}</a></div>
</div>
<div><iframe class="map" src="{MAP_EMBED}" title="{t["map_title"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>"""
    )
    return title, desc, body, [restaurant_schema(lang), breadcrumb_schema(trail_for("contact", lang))]


def blog_index(lang):
    t = T[lang]
    if lang == "en":
        title = "Blog | Butt Karahi Baku — Karahi, Biryani & Desi Food"
        desc = "Guides to Pakistani and Indian food in Baku from Butt Karahi: what karahi is, how to order biryani, and what to eat on Nizami Street."
        h1 = "Blog"
        intro = "Guides to the food we cook."
    else:
        title = "Bloq | Butt Karahi Bakı — Karahi, Biryani və Desi Yeməkləri"
        desc = "Butt Karahi-dən Bakıda Pakistan və Hindistan mətbəxi haqqında bələdçilər: karahi nədir, biryanini necə sifariş etmək olar və Nizami küçəsində nə yemək olar."
        h1 = "Bloq"
        intro = "Bişirdiyimiz yeməklər haqqında bələdçilər."
    items = []
    for post in blog_posts.POSTS:
        if not enabled("post-" + post["key"]):
            continue
        d = post[lang]
        items.append(
            f'<li class="card"><h2 style="font-size:1.35rem"><a href="{d["path"]}">{e(d["title_h1"])}</a></h2>'
            f'<p class="post-meta"><time datetime="{BUILD_DATE}">{BUILD_DATE}</time></p><p>{e(d["summary"])}</p>'
            f'<a href="{d["path"]}">{t["read_more"]} →</a></li>'
        )
    body = page_hero("blog", lang, h1, intro, trail_for("blog", lang)) + f'<section class="sec"><div class="wrap"><ul class="post-list">{"".join(items)}</ul></div></section>'
    return title, desc, body, [breadcrumb_schema(trail_for("blog", lang))]


def post_page(post, lang):
    d = post[lang]
    key = "post-" + post["key"]
    ctx = {"p": p, "sz": sz, "money": money, "path": lambda k: path(k, lang), "TEL": TEL, "PHONE": e(PHONE),
           "ADDRESS": e(BUSINESS["address_full"]), "HALAL": HALAL}
    content = d["body"](ctx)
    trail = trail_for(key, lang, d["title_h1"])
    body = (
        page_hero(key, lang, e(d["title_h1"]), f'<time datetime="{BUILD_DATE}">{BUILD_DATE}</time>', trail)
        + f'<article class="sec"><div class="wrap prose">{content}{order_buttons(lang)}</div></article>'
    )
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": d["title_h1"],
            "description": d["desc"],
            "inLanguage": lang,
            "datePublished": BUILD_DATE,
            "dateModified": BUILD_DATE,
            "mainEntityOfPage": url(key, lang),
            "image": SITE + "/assets/img/og-image.jpg",
            "author": {"@type": "Organization", "name": BUSINESS["name"], "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": BUSINESS["name"], "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/logo-512.png"}},
        },
        breadcrumb_schema(trail),
    ]
    if d.get("faqs"):
        faqs = d["faqs"](ctx)
        body += faq_html(faqs, lang)
        schemas.append(faq_schema(faqs))
    return d["title"], d["desc"], body, schemas


def privacy_page(lang):
    analytics_en = ("<p>We use Google Analytics 4 to count visits and clicks on the phone, WhatsApp, ordering and menu-download links. "
                    "It uses cookies and processes your IP address in shortened form. You can block it with your browser settings.</p>"
                    if PENDING["ga4_id"] else
                    "<p>This website sets no cookies and uses no analytics or advertising trackers.</p>")
    analytics_az = ("<p>Ziyarətləri və telefon, WhatsApp, sifariş və menyu yükləmə keçidlərinə klikləri saymaq üçün Google Analytics 4 istifadə edirik. "
                    "O, kukilərdən istifadə edir və IP ünvanınızı qısaldılmış formada emal edir. Brauzer ayarlarınızla onu bloklaya bilərsiniz.</p>"
                    if PENDING["ga4_id"] else
                    "<p>Bu sayt kuki yerləşdirmir və heç bir analitika və ya reklam izləyicisindən istifadə etmir.</p>")
    if lang == "en":
        title = "Privacy Policy | Butt Karahi Baku"
        desc = "How the Butt Karahi Baku website handles your data: no forms, no payment data, and what happens when you call, use WhatsApp or open Google Maps."
        h1 = "Privacy Policy"
        txt = (
            f"<p>This policy covers the website of {BUSINESS['name']}, {e(BUSINESS['address_full'])}.</p>"
            "<h2>What we collect</h2><p>This website has no sign-up, no contact form and no online payment. We do not collect your name, email or payment details through it.</p>"
            f"<h2>Analytics and cookies</h2>{analytics_en}"
            "<h2>Server logs</h2><p>Our hosting provider keeps standard server logs (IP address, browser, page requested, time) for security and to keep the site running. They are not used to identify you.</p>"
            "<h2>Third-party services</h2><p>The map on our contact page is provided by Google Maps, and the “Get directions” links open Google Maps. "
            "Calling us, messaging us on WhatsApp or ordering through a delivery platform is handled by that service under its own privacy policy.</p>"
            f"<h2>Questions</h2><p>Call us on <a href=\"{TEL}\">{e(PHONE)}</a>.</p>"
            f"<p class=\"post-meta\">Last updated: {BUILD_DATE}</p>"
        )
    else:
        title = "Məxfilik Siyasəti | Butt Karahi Bakı"
        desc = "Butt Karahi Bakı saytı məlumatlarınızla necə davranır: forma yoxdur, ödəniş məlumatı yoxdur; zəng, WhatsApp və Google Maps zamanı nə baş verir."
        h1 = "Məxfilik Siyasəti"
        txt = (
            f"<p>Bu siyasət {BUSINESS['name']} restoranının saytına aiddir: {e(BUSINESS['address_full'])}.</p>"
            "<h2>Nə toplayırıq</h2><p>Bu saytda qeydiyyat, əlaqə forması və onlayn ödəniş yoxdur. Sayt vasitəsilə adınızı, e-poçtunuzu və ya ödəniş məlumatlarınızı toplamırıq.</p>"
            f"<h2>Analitika və kukilər</h2>{analytics_az}"
            "<h2>Server qeydləri</h2><p>Hostinq provayderimiz təhlükəsizlik və saytın işləməsi üçün standart server qeydləri (IP ünvanı, brauzer, açılan səhifə, vaxt) saxlayır. Onlar sizi müəyyən etmək üçün istifadə edilmir.</p>"
            "<h2>Üçüncü tərəf xidmətləri</h2><p>Əlaqə səhifəsindəki xəritə Google Maps tərəfindən təqdim olunur, “Marşrutu göstər” keçidləri Google Maps-i açır. "
            "Bizə zəng, WhatsApp mesajı və ya çatdırılma platforması vasitəsilə sifariş həmin xidmətin öz məxfilik siyasəti ilə tənzimlənir.</p>"
            f"<h2>Suallar</h2><p>Bizə zəng edin: <a href=\"{TEL}\">{e(PHONE)}</a>.</p>"
            f"<p class=\"post-meta\">Son yenilənmə: {BUILD_DATE}</p>"
        )
    body = page_hero("privacy", lang, h1, "", trail_for("privacy", lang)) + f'<section class="sec"><div class="wrap prose">{txt}</div></section>'
    return title, desc, body, [breadcrumb_schema(trail_for("privacy", lang))]


def terms_page(lang):
    if lang == "en":
        title = "Terms of Use | Butt Karahi Baku"
        desc = "Terms of use for the Butt Karahi Baku website: menu and prices in Azerbaijani manat, allergies, ordering and use of our name and logo."
        h1 = "Terms of Use"
        txt = (
            "<h2>Menu and prices</h2><p>Prices on this website are in Azerbaijani manat (₼). We keep them the same as our printed menu; "
            "if they ever differ, the price on the menu in the restaurant applies. Dishes and prices may change.</p>"
            "<h2>Allergies</h2><p>Our dishes may contain nuts, dairy, gluten, eggs, seafood and other allergens. Please tell our team about any allergy before you order.</p>"
            "<h2>Ordering</h2><p>This website does not take orders or payments. Orders are placed by phone"
            + (", WhatsApp" if WA else "")
            + (" or through delivery platforms, under their own terms" if (PENDING["wolt_url"] or PENDING["bolt_url"]) else "")
            + ".</p>"
            "<h2>Our name and logo</h2><p>The Butt Karahi name and logo belong to the restaurant and may not be used without permission.</p>"
            f"<h2>Contact</h2><p><a href=\"{TEL}\">{e(PHONE)}</a> · {e(BUSINESS['address_full'])}</p>"
            f"<p class=\"post-meta\">Last updated: {BUILD_DATE}</p>"
        )
    else:
        title = "İstifadə Şərtləri | Butt Karahi Bakı"
        desc = "Butt Karahi Bakı saytının istifadə şərtləri: menyu və qiymətlər Azərbaycan manatı ilə, allergiyalar, sifariş, ad və loqodan istifadə."
        h1 = "İstifadə Şərtləri"
        txt = (
            "<h2>Menyu və qiymətlər</h2><p>Bu saytdakı qiymətlər Azərbaycan manatı (₼) ilədir. Onları çap olunmuş menyumuzla eyni saxlayırıq; "
            "fərq olarsa, restorandakı menyudakı qiymət tətbiq edilir. Yeməklər və qiymətlər dəyişə bilər.</p>"
            "<h2>Allergiyalar</h2><p>Yeməklərimizdə qoz-fındıq, süd məhsulları, qlüten, yumurta, dəniz məhsulları və digər allergenlər ola bilər. Sifarişdən əvvəl hər hansı allergiyanız barədə komandamıza deyin.</p>"
            "<h2>Sifariş</h2><p>Bu sayt sifariş və ödəniş qəbul etmir. Sifarişlər telefonla"
            + (", WhatsApp ilə" if WA else "")
            + (" və ya çatdırılma platformaları vasitəsilə (onların öz şərtləri ilə)" if (PENDING["wolt_url"] or PENDING["bolt_url"]) else "")
            + " verilir.</p>"
            "<h2>Adımız və loqomuz</h2><p>Butt Karahi adı və loqosu restorana məxsusdur və icazəsiz istifadə edilə bilməz.</p>"
            f"<h2>Əlaqə</h2><p><a href=\"{TEL}\">{e(PHONE)}</a> · {e(BUSINESS['address_full'])}</p>"
            f"<p class=\"post-meta\">Son yenilənmə: {BUILD_DATE}</p>"
        )
    body = page_hero("terms", lang, h1, "", trail_for("terms", lang)) + f'<section class="sec"><div class="wrap prose">{txt}</div></section>'
    return title, desc, body, [breadcrumb_schema(trail_for("terms", lang))]


def not_found():
    body = f"""<section class="page-hero"><div class="wrap"><h1>Page not found</h1>
<p>Sorry — this page does not exist. <span lang="az">Bu səhifə mövcud deyil.</span></p></div></section>
<section class="sec"><div class="wrap"><div class="btns">
<a class="btn green" href="/menu/">Menu</a><a class="btn outline" href="/">Home</a>
<a class="btn outline" href="/az/menyu/" lang="az">Menyu</a><a class="btn outline" href="/az/" lang="az">Əsas səhifə</a>
{call_btn("en", "btn")}</div></div></section>"""
    return page("404", "en", "Page not found | Butt Karahi Baku", "This page does not exist. See the Butt Karahi Baku menu or go to the homepage.", body, noindex=True)


BUILDERS = {
    "home": home, "menu": menu_page, "karahi": karahi_page, "biryani": biryani_page, "bbq": bbq_page,
    "halal": halal_page, "about": about_page, "contact": contact_page, "blog": blog_index,
    "privacy": privacy_page, "terms": terms_page,
}


# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
def build_assets(out):
    img = os.path.join(out, "assets", "img")
    os.makedirs(img, exist_ok=True)
    shutil.copytree(os.path.join(ASSETS, "fonts"), os.path.join(out, "assets", "fonts"), dirs_exist_ok=True)
    os.makedirs(os.path.join(out, "menu"), exist_ok=True)
    shutil.copyfile(os.path.join(ASSETS, "Butt-Karahi-Baku-Menu.pdf"), os.path.join(out, PDF_PATH.lstrip("/")))

    logo = Image.open(os.path.join(ASSETS, "butt-karahi-final-logo.webp")).convert("RGB")
    # Resized copies of the locked logo — no recolour, crop or edit.
    for size in (96, 192, 440, 680):
        logo.resize((size, size), Image.LANCZOS).save(os.path.join(img, f"logo-{size}.webp"), "WEBP", quality=86, method=6)
    logo.resize((512, 512), Image.LANCZOS).save(os.path.join(img, "logo-512.png"), optimize=True)
    logo.resize((192, 192), Image.LANCZOS).save(os.path.join(img, "icon-192.png"), optimize=True)
    logo.resize((32, 32), Image.LANCZOS).save(os.path.join(img, "favicon-32.png"), optimize=True)
    logo.resize((180, 180), Image.LANCZOS).save(os.path.join(out, "apple-touch-icon.png"), optimize=True)
    logo.save(os.path.join(out, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    # Open Graph image: the full logo, untouched, centred on the site's black.
    og = Image.new("RGB", (1200, 630), (22, 18, 16))
    og.paste(logo.resize((580, 580), Image.LANCZOS), (310, 25))
    og.save(os.path.join(img, "og-image.jpg"), "JPEG", quality=85, optimize=True, progressive=True)

    with open(os.path.join(out, "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump({
            "name": "Butt Karahi Baku", "short_name": "Butt Karahi", "start_url": "/",
            "display": "browser", "background_color": "#161210", "theme_color": "#161210",
            "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                      {"src": "/assets/img/logo-512.png", "sizes": "512x512", "type": "image/png"}],
        }, f, ensure_ascii=False, indent=1)


def write(out, rel, content):
    target = os.path.join(out, rel.lstrip("/"))
    if rel.endswith("/"):
        target = os.path.join(target, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)


def sitemap(keys):
    rows = []
    for k in keys:
        for lang in ("en", "az"):
            rows.append(
                f"<url><loc>{url(k, lang)}</loc><lastmod>{BUILD_DATE}</lastmod>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{url(k, "en")}"/>'
                f'<xhtml:link rel="alternate" hreflang="az" href="{url(k, "az")}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(k, "en")}"/></url>'
            )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(HERE), "public"))
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    build_assets(out)

    keys = [k for k in ROUTES if enabled(k)]
    for key in keys:
        for lang in ("en", "az"):
            if key.startswith("post-"):
                post = next(po for po in blog_posts.POSTS if "post-" + po["key"] == key)
                title, desc, body, schemas = post_page(post, lang)
                og_type = "article"
            else:
                title, desc, body, schemas = BUILDERS[key](lang)
                og_type = "website"
            write(out, path(key, lang), page(key, lang, title, desc, body, schemas, og_type))

    write(out, "/404.html", not_found())
    write(out, "/sitemap.xml", sitemap(keys))
    write(out, "/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    for name in (".htaccess", "_headers"):
        shutil.copyfile(os.path.join(HERE, "server", name), os.path.join(out, name))
    print(f"Built {len(keys) * 2} pages + 404 into {out}")


if __name__ == "__main__":
    main()
