# Butt Karahi Baku — website

Static, bilingual (EN default + AZ under `/az/`) website for **Butt Karahi** — Pakistani • Indian • Arabic restaurant, 156 Lev Tolstoy Street, Baku.

- `src/site_data.py` — **single source of truth**: business facts, the 129-item menu (from `Butt-Karahi-Baku-Menu-Final-v9.pdf`) and the **PENDING** switches for facts the client has not confirmed yet.
- `src/build.py` — generates every page, JSON-LD schema, sitemap (with hreflang), robots.txt and the icon set into `public/`.
- `src/blog_posts.py` — launch blog posts (EN + AZ).
- `tests/check_site.py` — pre-launch checks (129 items + prices on both menu pages, titles ≤ 60, one H1, canonical/hreflang, valid JSON-LD, internal links, no Urdu/Arabic script, no halal/WhatsApp claims while unconfirmed).

```bash
pip install pillow
python3 src/build.py && python3 tests/check_site.py
```

Upload the contents of `public/` to any static host (`.htaccess` for Apache/LiteSpeed/Hostinger, `_headers` for Netlify/Cloudflare Pages).

## Before launch — confirm with the client, then flip in `src/site_data.py` → `PENDING`

| Switch | Effect when set |
|---|---|
| `site_url` | Domain for canonical/hreflang/sitemap (placeholder `https://buttkarahi.az` — **domain not chosen**) |
| `halal_confirmed` | Adds `/halal/` + `/az/halal/`, the halal blog post, halal lines in hero/footer/FAQ/meta |
| `halal_certificate_note` | Certificate/supplier sentence on the halal page (only with the real document) |
| `whatsapp_confirmed` | WhatsApp buttons (`wa.me/994105199149`) in hero, contact, footer, mobile bar |
| `hours` / `hours_display` | Opening hours in schema and on every page (currently “coming soon — please call”) |
| `wolt_url` / `bolt_url` | Order buttons + `sameAs` |
| `instagram_url` / `facebook_url` | Footer links + `sameAs` |
| `geo`, `accepts_reservations` | Restaurant schema |
| `ga4_id` | GA4 + click events (phone, WhatsApp, Wolt/Bolt, PDF download); update privacy page wording/consent if needed |

Also open (brief §11): exact address format · “Lic Fry” name (published verbatim) · 3 unnamed 3 ₼ drinks (excluded) · Mutton Karahi 40/70 ₼ portion size · Arabic dishes · real dish photos (site launches with no food photos) · **all Azerbaijani text is a draft and must be reviewed by a native speaker.**
