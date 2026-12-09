#!/usr/bin/env python3
"""Builds the BrandU static site into /home/claude/site."""
import json, os

import os.path as _p
OUT = _p.join(_p.dirname(_p.dirname(_p.abspath(__file__))), 'site')
DOMAIN = 'https://brandu.co.in'
CITIES = 'Chennai, Coimbatore, Madurai, Trichy, Salem, Tirunelveli, Erode and Tiruppur'

MARK = ('<span class="mark" aria-hidden="true"><svg viewBox="0 0 100 100">'
        '<path d="M30 38 V58 A20 20 0 0 0 70 58 V34" fill="none" stroke="#0E0E10" stroke-width="18"></path>'
        '<path d="M49 36 L70 8 L91 36 Z" fill="#0E0E10"></path></svg></span>')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">')

ORG = {
    "@type": "ProfessionalService",
    "@id": DOMAIN + "/#org",
    "name": "BrandU",
    "alternateName": ["Brand You", "BrandYou", "BrandU Digital"],
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/assets/logo.svg",
    "image": DOMAIN + "/assets/logo.svg",
    "description": "BrandU is a website design, e-commerce, SEO (including AEO and GEO), app development and CRM agency based in Chennai, serving small and local businesses across Tamil Nadu, India.",
    "slogan": "Websites that bring you customers.",
    "areaServed": [{"@type": "City", "name": "Chennai"}, {"@type": "State", "name": "Tamil Nadu"}, {"@type": "Country", "name": "India"}],
    "address": {"@type": "PostalAddress", "addressLocality": "Chennai", "addressRegion": "Tamil Nadu", "addressCountry": "IN"},
    "telephone": "+91-99410-34335",
    "contactPoint": {"@type": "ContactPoint", "telephone": "+91-99410-34335", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Tamil"]},
    "knowsLanguage": ["en", "ta"],
    "priceRange": "₹₹",
    "knowsAbout": ["Website design", "E-commerce website development", "Online store", "Search engine optimisation", "Local SEO", "Google Business Profile",
                   "Answer engine optimisation", "Generative engine optimisation", "CRM software", "App development"],
    "makesOffer": [
        {"@type": "Offer", "name": "Website design", "price": "15000", "priceCurrency": "INR", "url": DOMAIN + "/website-design/"},
        {"@type": "Offer", "name": "Growth plan: website + 12 months SEO, AEO, GEO + CRM", "price": "60000", "priceCurrency": "INR", "url": DOMAIN + "/seo-aeo-geo/"},
        {"@type": "Offer", "name": "E-commerce website development", "url": DOMAIN + "/ecommerce-website-development/"},
        {"@type": "Offer", "name": "App development and custom CRM", "url": DOMAIN + "/app-development-crm/"}
    ]
}

NAV = [('/website-design/', 'Websites'), ('/ecommerce-website-development/', 'E-commerce'), ('/seo-aeo-geo/', 'SEO · AEO · GEO'),
       ('/app-development-crm/', 'Apps & CRM'), ('/#pricing', 'Pricing')]


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs, title='Questions people ask'):
    items = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    return (f'<section class="sec"><div class="wrap" style="max-width:880px"><h2 class="sr" style="margin-bottom:24px">{title}</h2>'
            f'<div class="faq">{items}</div></div></section>')


import hashlib as _h
def _ver(f):
    return _h.sha1(open(_p.join(OUT, 'assets', f), 'rb').read()).hexdigest()[:8]

def page(path, title, desc, body, schema_extra=None, crumbs=None, current=None):
    canon = DOMAIN + path
    graph = [ORG, {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "BrandU",
                   "publisher": {"@id": DOMAIN + "/#org"}, "inLanguage": "en-IN"},
             {"@type": "WebPage", "@id": canon + "#page", "url": canon, "name": title, "description": desc,
              "isPartOf": {"@id": DOMAIN + "/#site"}, "about": {"@id": DOMAIN + "/#org"}, "inLanguage": "en-IN"}]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (u, n) in enumerate(crumbs)]})
    graph += schema_extra or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    mnav = ''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Home')] + NAV + [('/app-development-crm/#case-studies', 'Case studies')])
    nav = ''.join(f'<a class="nl" href="{u}"' + (' aria-current="page"' if u == current else '') + f'>{n}</a>' for u, n in NAV)
    html = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{"noindex" if path == "/404.html" else "index, follow, max-image-preview:large"}">
<meta name="theme-color" content="#0E0E10">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BrandU">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/assets/og.png">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/style.css?v={_ver('style.css')}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a href="#main" style="position:absolute;left:-9999px">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="BrandU home">Brand{MARK}</a>
<nav class="nav" aria-label="Main">{nav}<a class="btn btn-ink btn-sm" href="/free-website-audit/">Free audit</a><details class="mnav"><summary aria-label="Open menu"><span></span><span></span><span></span></summary><div class="mnav-panel">{mnav}<a class="btn btn-lime" href="/free-website-audit/">Get a free audit →</a><a class="mnav-call" data-tel href="tel:+919941034335">Call +91 99410 34335</a></div></details></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap"><div>
<div style="flex:1 1 320px">
<p class="big">Brand{MARK}</p>
<p style="margin-top:14px;color:var(--soft);max-width:420px">BrandU is a website design, e-commerce, SEO, AEO, GEO, app development and CRM agency for businesses based in Chennai and working across Tamil Nadu, including {CITIES}.</p>
</div>
<nav aria-label="Services"><strong style="color:#fff">Services</strong><a href="/website-design/">Website design company in Tamil Nadu</a><a href="/ecommerce-website-development/">E-commerce website development</a><a href="/seo-aeo-geo/">SEO, AEO &amp; GEO services</a><a href="/app-development-crm/">App development &amp; CRM</a><a href="/free-website-audit/">Free website audit</a></nav>
<nav aria-label="Contact"><strong style="color:#fff">Contact</strong><a data-wa href="https://wa.me/919941034335" style="color:var(--lime);font-weight:700">WhatsApp +91 99410 34335</a><a data-tel href="tel:+919941034335">Call +91 99410 34335</a><a data-mail href="/free-website-audit/">hello@brandu.co.in</a><span style="color:var(--soft)">Mon–Sat, 10am–7pm</span></nav>
</div>
<p class="copy">© 2026 BrandU · brandu.co.in · <a href="/privacy/" style="color:inherit">Privacy policy</a></p>
</div></footer>
<div class="mbar"><a data-tel href="/free-website-audit/">Call</a><a data-wa href="/free-website-audit/">WhatsApp us</a></div>
<script src="/assets/main.js?v={_ver('main.js')}" defer></script>
</body>
</html>
'''
    target = os.path.join(OUT, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, 'w').write(html)


def audit_block(h='Is your website losing you customers?'):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="audit sr">
<div><h2 style="font-size:clamp(36px,5vw,68px);letter-spacing:-.045em;line-height:.98">{h}</h2>
<p style="margin-top:20px;font-size:17px;max-width:460px">Get a free audit of your website and Google listing on WhatsApp within 48 hours, with the exact fixes, whether you hire us or not.</p>
<a class="btn btn-ink" style="margin-top:28px" href="/free-website-audit/">Get my free audit →</a></div>
</div></div></section>'''


def hero(eyebrow, h1, lead, quick, ctas=None):
    ctas = ctas or '<a class="btn btn-ink" href="/free-website-audit/">Get a free audit →</a><a class="btn" data-wa="Hi BrandU, I want a quote." href="/free-website-audit/">WhatsApp for a quote</a>'
    return f'''<section class="wrap" style="padding-top:clamp(40px,6vw,80px);padding-bottom:clamp(48px,7vw,88px)">
<p class="eyebrow rv">{eyebrow}</p>
<h1 class="rv d1" style="font-size:clamp(40px,6vw,84px);max-width:1000px">{h1}</h1>
<p class="lead rv d2">{lead}</p>
<div class="ctas rv d3">{ctas}</div>
<div class="rv d4" style="margin-top:40px;max-width:860px;background:#fff;border:1.5px solid var(--lime-d);border-radius:18px;padding:22px 24px">
<p style="font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#5B5B55;margin-bottom:6px">Quick answer</p>
<p style="font-size:17px">{quick}</p></div>
</section>'''


exec(open(_p.join(_p.dirname(_p.abspath(__file__)), 'pages.py')).read())
print('built')
