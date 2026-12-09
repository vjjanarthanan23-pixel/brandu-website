# Page content. Executed by build.py.

# ---------------- HOME ----------------
home_faqs = [
    ("What does BrandU do?", "BrandU is a Chennai-based digital agency that designs websites and e-commerce stores, does SEO, AEO and GEO so businesses show up on Google, Google Maps and AI assistants, and builds apps and CRM software to manage leads."),
    ("How much does a website cost in Tamil Nadu with BrandU?", "A custom 5-page business website starts at ₹15,000 one-time. The Growth plan, with the website, 12 months of SEO, AEO and GEO, and a lead CRM, is ₹60,000 per year. Apps and custom CRM are quoted per project."),
    ("Do you build e-commerce websites?", "Yes. BrandU builds e-commerce websites and online stores for Tamil Nadu businesses, with UPI, card and cash-on-delivery payments, product and order management, shipping integration, WhatsApp order alerts and product SEO."),
    ("What are AEO and GEO?", "AEO (answer engine optimisation) and GEO (generative engine optimisation) structure your website so AI assistants like ChatGPT, Gemini, Perplexity and Google AI Overviews can understand it and recommend your business in their answers."),
    ("Who owns the website and domain?", "You do. The domain is registered in your business name, and if you ever leave, you get the full website files."),
    ("Is the CRM really included?", "Yes. On the Growth plan, the BrandU lead CRM is included while your plan is active. After that it can continue as a small monthly subscription."),
    ("How fast will I see results from SEO?", "Your Google Business Profile usually improves first, within weeks. Google rankings for competitive keywords build over 3 to 6 months of steady work."),
    ("Do you work outside Chennai?", f"Yes. BrandU works with businesses across Tamil Nadu, including {CITIES}, over phone, WhatsApp and video calls, and in person where needed."),
]

checks = ''.join(f'<button type="button" class="chk" aria-pressed="{"true" if i == 0 else "false"}"><i></i>{t}</button>' for i, t in enumerate([
    'Customers find me on Google Maps', 'My website loads fast on mobile', 'Visitors can WhatsApp me in one tap',
    'I get new Google reviews every month', 'Every enquiry is tracked till it closes']))

industries = ['RO &amp; water services', 'Clinics &amp; hospitals', 'Interiors &amp; builders', 'Home automation', 'Salons &amp; spas',
              'Photographers', 'Restaurants', 'Schools &amp; coaching centres', 'Retail shops']
mq = ''.join(f'<span>{x}</span><b>✦</b>' for x in industries) * 2

home = f'''
<section class="wrap hero">
<div>
<p class="pill rv"><span class="dot"></span>Website design · SEO · AEO · GEO · CRM</p>
<h1 class="rv d1">Websites that bring you <span class="rot"><span><i>customers.</i></span></span></h1>
<p class="lead rv d2">BrandU is a Chennai-based website design, e-commerce, SEO and CRM agency working with businesses across Tamil Nadu. We build your website or online store, get you found on Google, Google Maps and AI assistants like ChatGPT, and give you a CRM to close every lead.</p>
<div class="ctas rv d3"><a class="btn btn-ink" href="/free-website-audit/">Get my free audit →</a><a class="btn" href="#check">Check my score in 30s</a></div>
<div class="ticks rv d4"><span>✓ Live in 7 days</span><span>✓ Domain in your name</span><span>✓ Tamil &amp; English support</span></div>
</div>
<div class="hero-side" aria-hidden="true">
<div class="dash fl rv d2"><small><span>Sample client dashboard</span><span>Illustration</span></small>
<p style="margin-top:18px;font-size:14px;color:var(--soft)">Website enquiries</p>
<p style="font-family:var(--h);font-size:34px;font-weight:700;line-height:1.1">Growing every month</p>
<div class="bars"><i style="height:22%;animation-delay:.4s"></i><i style="height:34%;animation-delay:.5s"></i><i style="height:41%;animation-delay:.6s"></i><i style="height:55%;animation-delay:.7s"></i><i style="height:70%;animation-delay:.8s"></i><i style="height:100%;animation-delay:.9s"></i></div></div>
<div class="badge b1 fl">Top 3 on Google Maps</div>
<div class="badge b2 fl">Recommended in AI answers</div>
</div>
</section>

<div class="marquee" aria-label="Industries we build websites for"><div>{mq}</div></div>

<section class="sec" style="padding-bottom:0"><div class="wrap">
<p class="eyebrow sr">Where customers look today</p>
<h2 class="sr" style="max-width:860px;margin-bottom:40px">Your next customer is searching right now. We make sure they find <span class="hl">you</span>, not your competitor.</h2>
<div class="row" aria-hidden="true">
<div class="card hov sr"><p class="tag" style="font-size:12px">GOOGLE SEARCH</p><div class="search">website designers near me</div><div class="res"><p style="font-size:12px;color:#3E6B00;font-weight:600">yourbusiness.in</p><p style="font-size:16px;font-weight:700;color:#1A0DAB">Your Business | Trusted Service in Your Area</p></div></div>
<div class="card hov sr"><p class="tag" style="font-size:12px">GOOGLE MAPS</p><div class="map"><i class="fl" style="animation-duration:2.4s"></i></div><div class="res" style="display:flex;justify-content:space-between"><b>Your Business</b><span>★★★★★</span></div></div>
<div class="card ink hov sr"><p class="tag" style="font-size:12px">AI ASSISTANTS</p><div class="q">Best RO service near Kolathur?</div><div class="a">I'd recommend <b>Your Business</b>. Same-day service and great reviews.</div></div>
</div>
<p class="muted" style="margin-top:16px;font-size:13px">Illustrations of where your business can appear.</p>
</div></section>

<section class="sec" id="services"><div class="wrap">
<p class="eyebrow sr">What we do</p>
<h2 class="sr" style="margin-bottom:40px">Be seen. Be chosen. Close the sale.</h2>
<div class="row" style="--x:0">
<a class="card sr" href="/website-design/"><span class="tag">01 · BE SEEN</span><h3>Website design</h3><p class="muted">Fast, animated, mobile-first business websites that turn visitors into calls and WhatsApp enquiries.</p><ul><li>✓ Custom design, not a template</li><li>✓ WhatsApp, call &amp; enquiry built in</li><li>✓ Domain in your name</li></ul><span class="more">Website design →</span></a>
<a class="card sr" href="/ecommerce-website-development/"><span class="tag">01B · SELL ONLINE</span><h3>E-commerce websites</h3><p class="muted">Online stores with UPI and card payments, WhatsApp orders, inventory and shipping, ready to sell from day one.</p><ul><li>✓ UPI, cards &amp; COD</li><li>✓ Easy product &amp; order management</li><li>✓ Product SEO for Google Shopping</li></ul><span class="more">E-commerce →</span></a>
<a class="card lime sr" href="/seo-aeo-geo/"><span class="tag">02 · BE CHOSEN</span><h3>SEO · AEO · GEO</h3><p>Rank on Google and Google Maps, and get recommended by ChatGPT, Gemini and Google AI Overviews.</p><ul><li>✓ Google Business Profile growth</li><li>✓ A page for every area you serve</li><li>✓ Monthly report in plain words</li></ul><span class="more">SEO, AEO &amp; GEO →</span></a>
<a class="card ink sr" href="/app-development-crm/"><span class="tag">03 · CLOSE THE SALE</span><h3>Apps &amp; CRM</h3><p class="muted">A simple CRM for every lead, with follow-up reminders, plus custom booking, billing and business apps.</p><ul><li>✓ Lead CRM included in Growth plan</li><li>✓ WhatsApp lead alerts</li><li>✓ Web &amp; mobile apps on request</li></ul><span class="more">Apps &amp; CRM →</span></a>
</div></div></section>

<section class="sec dark" id="check"><div class="wrap" style="max-width:1080px;display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1 1 340px;min-width:0">
<p class="eyebrow" style="color:var(--lime)">30-second check</p>
<h2 style="font-size:clamp(32px,4.4vw,56px)">How many customers are you missing?</h2>
<p class="muted" style="margin-top:16px">Tap what's true for your business today.</p>
<div class="score-box" aria-live="polite"><p style="font-size:14px;color:var(--soft)">Your online score</p>
<p class="score"><span id="score-num">20</span><small>/100</small></p>
<div class="meter"><i id="score-meter" style="width:20%"></i></div>
<p id="score-verdict" style="margin:16px 0 20px;font-size:15px"></p>
<a class="btn btn-lime" style="display:block" href="/free-website-audit/">Fix my score: free audit →</a></div>
</div>
<div style="flex:1 1 400px;min-width:0;display:flex;flex-direction:column;gap:12px">{checks}</div>
</div></section>

<section class="sec" style="padding-bottom:0"><div class="wrap"><div class="card sr" style="padding:clamp(28px,5vw,64px);flex-direction:row;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:999 1 420px;min-width:0"><h2 style="font-size:clamp(30px,4vw,52px)">You're looking at our portfolio.</h2><p class="muted" style="margin-top:16px;font-size:17px;max-width:520px">This page is built the way we build yours: the motion, the speed, and the structure Google and AI assistants read. Like how it feels? Your customers will too.</p></div>
<div style="flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:10px"><div class="okrow"><span>Loads fast on mobile data</span><b>✓</b></div><div class="okrow"><span>Schema for Google &amp; AI</span><b>✓</b></div><div class="okrow"><span>One tap to call or WhatsApp</span><b>✓</b></div></div>
</div></div></section>

<section class="sec" id="work"><div class="wrap">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;margin-bottom:32px"><h2 class="sr">Recent work</h2><p class="muted">Live sites. Tap to visit.</p></div>
<div class="row">
<a class="card hov sr" href="https://www.janushautomation.in" target="_blank" rel="noopener"><div class="shot"><img src="/assets/work/janush-automation.webp" width="960" height="600" loading="lazy" alt="Janush Automation website home page: wired home automation in Chennai"></div><div class="work-meta"><div><p class="muted" style="font-size:13px;font-weight:600">Home automation · Website + SEO</p><h3 style="font-size:24px;margin-top:6px">Janush Automation</h3></div><span aria-hidden="true">↗</span></div></a>
<a class="card hov sr" href="https://myshoot.in" target="_blank" rel="noopener"><div class="shot"><img src="/assets/work/myshoot.webp" width="960" height="600" loading="lazy" alt="MyShoot.in website home page: book a photographer in Chennai and Tamil Nadu"></div><div class="work-meta"><div><p class="muted" style="font-size:13px;font-weight:600">Booking platform · Website + CRM</p><h3 style="font-size:24px;margin-top:6px">MyShoot.in</h3></div><span aria-hidden="true">↗</span></div></a>
<a class="card lime sr" href="/free-website-audit/" style="justify-content:space-between;min-height:320px"><div class="ybiz" aria-hidden="true"><div class="ybar"><i></i><i></i><i></i><span>yourbusiness.in</span></div><div class="ybody"><b></b><b style="width:70%"></b><b style="width:45%"></b><em>WhatsApp us</em></div><span class="spin yplus">+</span></div><div><h3>Your business here.</h3><p style="margin-top:10px;font-weight:600">Start with a free audit →</p></div></a>
</div></div></section>

<section class="sec dark" id="pricing"><div class="wrap">
<p class="eyebrow">Pricing</p>
<h2 style="max-width:720px;margin-bottom:40px">Website design and SEO pricing. No surprise bills.</h2>
<div class="row" style="align-items:stretch">
<div class="card plan sr"><h3>Website</h3><p class="price">₹15,000<small style="color:var(--soft)"> one-time</small></p><ul><li>✓ Custom 5-page business website</li><li>✓ Google Business Profile setup</li><li>✓ WhatsApp &amp; enquiry form</li><li>✓ Domain &amp; hosting for year one</li></ul><a class="btn" href="/free-website-audit/">Start with Website</a></div>
<div class="card plan lime sr" style="color:var(--ink)"><span class="pop">MOST POPULAR</span><h3>Growth</h3><p class="price">₹60,000<small> / year</small></p><ul><li>✓ Custom 5-page website</li><li>✓ 12 months SEO · AEO · GEO</li><li>✓ Area pages + monthly content</li><li>✓ Lead CRM included</li><li>✓ Monthly results report</li></ul><a class="btn btn-ink" href="/free-website-audit/">Choose Growth</a></div>
<div class="card plan sr"><h3>Apps &amp; CRM</h3><p class="price">Custom<small style="color:var(--soft)"> quote</small></p><ul><li>✓ Booking, billing &amp; staff apps</li><li>✓ CRM built around your process</li><li>✓ Web + mobile</li><li>✓ Ongoing support plans</li></ul><a class="btn" href="/app-development-crm/">See Apps &amp; CRM</a></div>
</div>
<p style="margin-top:24px;font-size:14px;color:var(--soft)">Add-ons: premium animated design, extra pages, professional photo &amp; video shoots.</p>
</div></section>

<section class="sec" id="process"><div class="wrap">
<h2 class="sr" style="margin-bottom:40px">From first call to first lead</h2>
<div class="row">
<div class="step sr"><b>01</b><h3>Free audit</h3><p>We check your website and Google presence and show what's costing you customers.</p></div>
<div class="step sr"><b>02</b><h3>Design in 7 days</h3><p>Pick a style, share your content. Two rounds of changes included.</p></div>
<div class="step sr"><b>03</b><h3>Launch &amp; get found</h3><p>Google, Maps and AI-ready from day one. CRM switched on.</p></div>
<div class="step ink sr"><b>04</b><h3>Grow every month</h3><p>More reviews, new content, clear reports on calls and enquiries.</p></div>
</div></div></section>

{audit_block()}
{faq_html(home_faqs)}
'''
page('/', 'BrandU | Website Design & SEO Company in Chennai, Tamil Nadu',
     'Chennai-based BrandU builds websites, online stores, SEO, AEO, GEO, apps and CRM for businesses across Tamil Nadu. Get found on Google, Maps and ChatGPT.',
     home, [faq_schema(home_faqs)])


WHY = f'''<section class="sec" style="padding-bottom:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">Why businesses choose BrandU</h2>
<div class="row">
<div class="step sr"><b>7 days</b><h3>Fast delivery</h3><p>Most business websites go live within a week of getting your content.</p></div>
<div class="step sr"><b>100%</b><h3>You own it</h3><p>Domain in your name and full website files if you ever leave. No lock-in.</p></div>
<div class="step sr"><b>1 team</b><h3>Website to sales</h3><p>Design, SEO, AEO, GEO, CRM and apps under one roof, so nothing falls between vendors.</p></div>
<div class="step ink sr"><b>தமிழ்</b><h3>Local support</h3><p>Talk to us in Tamil or English, on WhatsApp, phone or in person across Tamil Nadu.</p></div>
</div></div></section>'''

# ---------------- WEBSITE DESIGN ----------------
wd_faqs = [
    ("How much does website design cost in Tamil Nadu?", "With BrandU, a custom 5-page business website costs ₹15,000 one-time, including Google Business Profile setup, WhatsApp and enquiry form, and domain and hosting for the first year. Premium animated designs and extra pages are add-ons."),
    ("How long does it take to build a website?", "Most BrandU business websites go live in 7 days once we have your logo, photos and service details."),
    ("Is the website mobile friendly and SEO ready?", "Yes. Every site is designed mobile-first, loads fast on mobile data, and ships with titles, meta descriptions, schema markup, a sitemap and Google Search Console setup."),
    ("Can I edit the website myself?", "Small text and price changes are included in our support. If you want to edit often, we can add a simple editor for your pages."),
    ("Do you redesign old websites?", "Yes. We rebuild slow or outdated websites and set up 301 redirects so you keep your existing Google rankings."),
]
wd = hero('Website design company in Chennai &amp; Tamil Nadu',
          'Website design for local businesses that brings <span class="hl">real enquiries</span>.',
          f'BrandU designs fast, mobile-first business websites for clinics, shops, service companies and startups across Tamil Nadu, including {CITIES}.',
          'BrandU is a website design company in Chennai, serving all of Tamil Nadu, that builds custom 5-page business websites from ₹15,000, live in 7 days, with WhatsApp, call and enquiry buttons, SEO basics and Google Business Profile setup included. The domain is registered in your name.')
wd += f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">What's included in every website</h2>
<div class="row">
<div class="card sr"><h3>Custom design</h3><p class="muted">Designed for your brand and customers, with light animation that feels premium without slowing the site down.</p></div>
<div class="card sr"><h3>Built to convert</h3><p class="muted">Sticky WhatsApp and call buttons, enquiry forms and clear offers on every page, so visitors contact you instead of leaving.</p></div>
<div class="card sr"><h3>SEO-ready from day one</h3><p class="muted">Keyword-based page titles, schema markup, sitemap, fast loading and Google Search Console setup.</p></div>
<div class="card sr"><h3>Google Business Profile</h3><p class="muted">We set up or clean up your Google Maps listing so local customers can find, call and review you.</p></div>
<div class="card sr"><h3>Domain &amp; hosting</h3><p class="muted">Domain in your name, secure HTTPS hosting for the first year, and daily-ready backups.</p></div>
<div class="card sr"><h3>Yours to keep</h3><p class="muted">If you ever leave, you get the full website files. No lock-in.</p></div>
</div></div></section>
<section class="sec dark"><div class="wrap">
<h2 style="margin-bottom:16px">Who we build websites for</h2>
<p class="lead" style="margin-bottom:32px">Local businesses whose customers search on Google before they call.</p>
<div class="row">{''.join(f'<div class="card plan" style="padding:22px 26px"><h3 style="font-size:22px">{x}</h3></div>' for x in industries)}</div>
</div></section>
<section class="sec"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">How our website design process works</h2>
<div class="row">
<div class="step sr"><b>01</b><h3>Free audit &amp; call</h3><p>We review your current site or Google listing and understand your customers.</p></div>
<div class="step sr"><b>02</b><h3>Pick a style</h3><p>Choose from clean, bold, premium or local design styles. Share your content checklist.</p></div>
<div class="step sr"><b>03</b><h3>Design &amp; build</h3><p>We design and build in 7 days. Two rounds of changes included.</p></div>
<div class="step ink sr"><b>04</b><h3>Launch</h3><p>We connect your domain, submit to Google and hand over everything.</p></div>
</div></div></section>
{WHY}
{audit_block('Get a website that brings customers.', 'Website design')}
{faq_html(wd_faqs, 'Website design questions')}
'''
page('/website-design/', 'Website Design Company in Chennai | From ₹15,000 | BrandU',
     'Custom, mobile-first website design for local businesses in Chennai, Coimbatore, Madurai and across Tamil Nadu. SEO-ready, live in 7 days, from ₹15,000.',
     wd, [faq_schema(wd_faqs), {"@type": "Service", "name": "Website design", "serviceType": "Website design", "provider": {"@id": DOMAIN + "/#org"}, "areaServed": "Tamil Nadu", "offers": {"@type": "Offer", "price": "15000", "priceCurrency": "INR"}}],
     [('/', 'Home'), ('/website-design/', 'Website design')], '/website-design/')

# ---------------- SEO AEO GEO ----------------
seo_faqs = [
    ("What is the difference between SEO, AEO and GEO?", "SEO helps your website rank in Google search results. AEO (answer engine optimisation) helps your business appear as the direct answer in Google featured snippets, AI Overviews and voice search. GEO (generative engine optimisation) helps AI assistants like ChatGPT, Gemini and Perplexity recommend your business."),
    ("How do I get my business recommended by ChatGPT?", "AI assistants recommend businesses they can clearly understand and verify. That means a website with clear answers about your services, prices and area, structured data, consistent business details across Google and directories, real reviews, and mentions on trusted local sites. BrandU sets all of this up."),
    ("How much do SEO services cost in Tamil Nadu?", "BrandU's Growth plan is ₹60,000 per year and includes a custom website, 12 months of SEO, AEO and GEO, area pages, monthly content, a lead CRM and a monthly report."),
    ("How long does local SEO take?", "Google Maps and Google Business Profile improvements usually show within weeks. Ranking for competitive keywords on Google usually takes 3 to 6 months of consistent work."),
    ("Do you guarantee first-page rankings?", "No honest agency can guarantee rankings, because Google and AI assistants decide. We commit to the work, share monthly reports on calls, enquiries and rankings, and keep improving what moves results."),
]
seo = hero('SEO, AEO &amp; GEO services in Chennai &amp; Tamil Nadu',
           'Get found on Google, Google Maps and <span class="hl">AI answers</span>.',
           'Customers now ask Google, Maps and AI assistants like ChatGPT who to call. BrandU makes sure the answer is your business.',
           'BrandU provides SEO, local SEO, AEO and GEO services in Chennai and across Tamil Nadu. We optimise your website and Google Business Profile so your business ranks on Google and Google Maps and gets recommended by AI assistants like ChatGPT, Gemini, Perplexity and Google AI Overviews. Plans start at ₹60,000 per year including the website and a lead CRM.')
seo += f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">Three ways customers find you, one plan</h2>
<div class="row">
<div class="card sr"><span class="tag">SEO</span><h3>Rank on Google</h3><p class="muted">Keyword research, service and area pages, on-page SEO, technical fixes, speed and internal linking for searches like "best clinic in Coimbatore" or "AC service near me".</p></div>
<div class="card lime sr"><span class="tag">LOCAL SEO &amp; AEO</span><h3>Win Google Maps &amp; answers</h3><p>Google Business Profile optimisation, review growth, local citations, FAQ content and schema so you appear in the Maps top 3, featured snippets and AI Overviews.</p></div>
<div class="card ink sr"><span class="tag">GEO</span><h3>Get recommended by AI</h3><p class="muted">Clear, fact-based content, structured data, llms.txt, consistent business details and trusted mentions, so ChatGPT, Gemini and Perplexity can recommend you by name.</p></div>
</div></div></section>
<section class="sec dark"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:48px">
<div style="flex:1 1 360px"><h2>What you get every month</h2><p class="lead">Steady work that compounds, with a report you can actually read.</p></div>
<div style="flex:1 1 420px;display:flex;flex-direction:column;gap:12px">
{''.join(f'<div class="okrow" style="border-color:#3A3A36"><span>{x}</span><b style="color:var(--lime)">✓</b></div>' for x in ['New service or area pages written for search', 'Google Business Profile posts, photos and review replies', 'FAQ and answer content for AI assistants', 'Technical and speed checks', 'Ranking, call and enquiry report'])}
</div></div></section>
{WHY}
{audit_block('See where you rank today. Free.', 'SEO, AEO & GEO')}
{faq_html(seo_faqs, 'SEO, AEO and GEO questions')}
'''
page('/seo-aeo-geo/', 'SEO Company in Chennai | SEO, AEO & GEO Services | BrandU',
     'Local SEO, AEO and GEO services in Tamil Nadu. Rank on Google and Google Maps and get recommended by ChatGPT, Gemini and AI Overviews. Free SEO audit.',
     seo, [faq_schema(seo_faqs), {"@type": "Service", "name": "SEO, AEO and GEO", "serviceType": "Search engine optimisation", "provider": {"@id": DOMAIN + "/#org"}, "areaServed": "Tamil Nadu", "offers": {"@type": "Offer", "price": "60000", "priceCurrency": "INR"}}],
     [('/', 'Home'), ('/seo-aeo-geo/', 'SEO, AEO & GEO')], '/seo-aeo-geo/')

# ---------------- APPS & CRM ----------------
app_faqs = [
    ("What is a CRM and does a small business need one?", "A CRM (customer relationship management) system keeps every enquiry, customer and follow-up in one place. If you get leads from your website, WhatsApp, calls and Instagram and sometimes forget to follow up, a simple CRM pays for itself quickly."),
    ("How much does CRM software cost with BrandU?", "The BrandU lead CRM is included free with the Growth plan while the plan is active. Custom CRM software built around your process is quoted per project after a free call."),
    ("Do you build mobile apps?", "Yes. We build web apps and mobile apps for bookings, billing, staff tracking, customer portals and internal operations."),
    ("Can the CRM send WhatsApp alerts?", "Yes. New website enquiries can alert you on WhatsApp instantly so you reply first."),
    ("Is my business data safe?", "Each client's data is kept separate with secure logins and role-based access, hosted on reliable cloud infrastructure with backups."),
]
app = hero('App development &amp; CRM software in Chennai',
           'Apps and CRM that make sure <span class="hl">no lead is lost</span>.',
           'From a simple lead CRM to custom booking, billing and staff apps, BrandU builds software around how your business actually works.',
           'BrandU is an app development and CRM company in Chennai, Tamil Nadu. We provide a ready lead CRM for small businesses, included free with our Growth plan, and build custom web and mobile apps such as booking systems, billing tools, staff apps and customer portals.')
app += f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">BrandU lead CRM</h2>
<div class="row">
<div class="card sr"><h3>Every lead in one place</h3><p class="muted">Website, WhatsApp, call and Instagram enquiries land in one list with their source.</p></div>
<div class="card sr"><h3>Follow-up reminders</h3><p class="muted">Set the next call date and get reminded, so warm leads don't go cold.</p></div>
<div class="card sr"><h3>Pipeline at a glance</h3><p class="muted">New, contacted, quoted, won, lost. See where every deal stands.</p></div>
<div class="card lime sr"><h3>WhatsApp alerts</h3><p>New website enquiries reach your phone instantly.</p></div>
</div></div></section>
<section class="sec dark"><div class="wrap">
<h2 style="margin-bottom:32px">Custom apps we build</h2>
<div class="row">{''.join(f'<div class="card plan"><h3 style="font-size:22px">{t}</h3><p class="muted">{d}</p></div>' for t, d in [('Booking &amp; appointments', 'For clinics, salons, studios and service teams.'), ('Billing &amp; quotations', 'Quotes, invoices and payment tracking in one app.'), ('Staff &amp; field service', 'Job assignment, attendance and service reports.'), ('Customer portals', 'Let customers track orders, AMC and service history.')])}</div>
</div></section>

<section class="sec" id="case-studies" style="padding-top:0"><div class="wrap">
<p class="eyebrow sr">Case studies</p>
<h2 class="sr" style="max-width:860px;margin-bottom:16px">CRMs and booking apps we built and run every day</h2>
<p class="lead sr" style="margin-bottom:40px">We don't just sell CRMs. Our own businesses run on them. Client names and figures are blurred to protect their privacy.</p>

<article class="cs sr">
<div class="cs-head"><span class="tag">CASE STUDY 01 · PHOTOGRAPHY PLATFORM</span><h3>MyShoot: from enquiry to booked shoot, online</h3>
<p class="muted">MyShoot is a photographer booking platform in Chennai and Tamil Nadu. Bookings used to be handled on calls and WhatsApp, with leads tracked in Excel. We built a customer booking app and a CRM that work as one system.</p></div>
<figure class="cs-shot"><img src="/assets/work/myshoot-booking-app.webp" width="1010" height="672" loading="lazy" alt="MyShoot booking app home: pick your event, date and location to see the shoot price"><figcaption>book.myshoot.in: customers pick event, date and area and see the price instantly.</figcaption></figure>
<ol class="flow">
<li><b>Enquiry</b><span>From the website, booking app, WhatsApp or calls, logged in the CRM.</span></li>
<li><b>Quotation link</b><span>The team sends a quotation link the client opens on their phone.</span></li>
<li><b>Accept &amp; sign</b><span>The client accepts and signs online, then fills the booking form on the same page.</span></li>
<li><b>Advance payment</b><span>The booking is confirmed with an online advance (30% for event shoots).</span></li>
<li><b>Shoot &amp; delivery</b><span>Post-production is tracked stage by stage until photos are delivered.</span></li>
</ol>
<div class="cs-grid">
<figure class="cs-shot"><img src="/assets/work/myshoot-crm-pipeline.webp" width="1280" height="592" loading="lazy" alt="MyShoot CRM sales pipeline with stages Contacted, Consultation, Quotation, Negotiation, Won and Lost"><figcaption>CRM pipeline: every prospect moves from Contacted to Won, with follow-up alerts and one-tap call or WhatsApp.</figcaption></figure>
<figure class="cs-shot cs-phone"><img src="/assets/work/myshoot-app-offer.webp" width="329" height="534" loading="lazy" alt="MyShoot app welcome offer that unlocks a discount when the app is installed"><figcaption>An in-app offer that rewards installing the app.</figcaption></figure>
</div>
<ul class="cs-points"><li>✓ Booking app that installs like a real app</li><li>✓ Sales pipeline with follow-up reminders</li><li>✓ Quotation, e-sign and booking form in one link</li><li>✓ Post-production tracker: files → selection → editing → review → delivery</li></ul>
</article>

<article class="cs sr">
<div class="cs-head"><span class="tag">CASE STUDY 02 · HOME AUTOMATION &amp; INTERIORS</span><h3>Janush CRM: leads, quotations and GST billing in one workspace</h3>
<p class="muted">Janush Automation sells home automation, security and interior projects in Chennai. Each project needs a site study, a detailed quotation and GST-correct invoices. We built a private CRM for the company's whole sales and billing cycle.</p></div>
<div class="cs-grid">
<figure class="cs-shot"><img src="/assets/work/janush-crm-login.webp" width="620" height="560" loading="lazy" alt="Janush CRM secure sign-in screen"><figcaption>A secure team workspace with individual logins.</figcaption></figure>
<ol class="flow">
<li><b>Lead</b><span>Every enquiry captured with source, site and requirement.</span></li>
<li><b>Site study</b><span>The client's electrical plan and room details are recorded against the lead.</span></li>
<li><b>Quotation</b><span>Itemised quotations, labelled by project type (automation, interiors and more).</span></li>
<li><b>Invoice</b><span>GST invoices in one continuous financial-year series.</span></li>
<li><b>Payments &amp; accounts</b><span>Payments and dues tracked per client and per year.</span></li>
</ol>
</div>
</article>
</div></section>
{WHY}
{audit_block('Tell us how you work. We will build around it.', 'App development or CRM')}
{faq_html(app_faqs, 'App development and CRM questions')}
'''
page('/app-development-crm/', 'App Development & CRM Software Company in Chennai | BrandU',
     'Lead CRM for small businesses and custom app development in Tamil Nadu: booking, billing, staff and customer apps. CRM free with the BrandU Growth plan.',
     app, [faq_schema(app_faqs), {"@type": "Service", "name": "App development and CRM software", "serviceType": "Software development", "provider": {"@id": DOMAIN + "/#org"}, "areaServed": "Tamil Nadu"}],
     [('/', 'Home'), ('/app-development-crm/', 'App development & CRM')], '/app-development-crm/')


# ---------------- E-COMMERCE ----------------
ec_faqs = [
    ("How much does an e-commerce website cost in Tamil Nadu?", "It depends on the number of products, payment and shipping setup, and custom features. BrandU shares a fixed quote after a free call, with no hidden yearly platform fees for features you do not use."),
    ("Which payment methods can my online store accept?", "UPI (GPay, PhonePe, Paytm), debit and credit cards, net banking, wallets and cash on delivery, through Indian payment gateways such as Razorpay or Cashfree."),
    ("Do you use Shopify, WooCommerce or custom code?", "We recommend what fits your business. Shopify suits stores that want an all-in-one platform, WooCommerce suits WordPress users, and a custom-built store suits brands that want speed, full control and no monthly platform fee."),
    ("Can you set up shipping across India?", "Yes. We integrate shipping partners such as Shiprocket or Delhivery for pincode checks, automatic shipping labels and order tracking for your customers."),
    ("Will my products show on Google?", "Yes. We add product schema, SEO-friendly product and category pages, and connect Google Merchant Center so your products can appear in Google Shopping results."),
    ("Can I manage products and orders myself?", "Yes. You get an easy dashboard to add products, change prices and stock, and manage orders, plus WhatsApp alerts for every new order."),
    ("How long does it take to launch an online store?", "A standard online store with up to 50 products usually launches in 2 to 3 weeks once product photos and details are ready."),
]
ec = hero('E-commerce website development in Chennai &amp; Tamil Nadu',
          'Online stores that turn visitors into <span class="hl">paid orders</span>.',
          f'BrandU builds fast, mobile-first e-commerce websites for Tamil Nadu brands, shops and makers who want to sell across India, with UPI payments, shipping and WhatsApp order alerts built in.',
          'BrandU is an e-commerce website development company in Chennai, building online stores for brands across Tamil Nadu. We build online stores with UPI, card and cash-on-delivery payments, product and order management, shipping integration across India, WhatsApp order alerts, and product SEO so your products show on Google. Most stores launch in 2 to 3 weeks.')
ec += f"""
<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">Everything your online store needs</h2>
<div class="row">
{''.join(f'<div class="card sr"><h3>{t}</h3><p class="muted">{d}</p></div>' for t, d in [
 ('Beautiful product pages', 'Large photos, variants like size and colour, reviews and clear prices that make people want to buy.'),
 ('UPI &amp; card payments', 'GPay, PhonePe, Paytm, cards, net banking and COD through trusted Indian payment gateways.'),
 ('Fast, simple checkout', 'Guest checkout, pincode check and saved addresses, built to cut abandoned carts on mobile.'),
 ('Order &amp; stock dashboard', 'Add products, update stock and prices, and track every order from one easy screen.'),
 ('Shipping across India', 'Shiprocket or Delhivery integration with auto labels, tracking links and delivery updates.'),
 ('WhatsApp order alerts', 'Instant alerts for every new order, plus order updates your customers can receive on WhatsApp.'),
 ('Discounts &amp; offers', 'Coupon codes, festival sales, free-shipping thresholds and combo offers.'),
 ('GST-ready invoices', 'Automatic invoices with your GSTIN, HSN codes and tax breakup for every order.'),
])}
</div></div></section>

<section class="sec dark"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:48px">
<div style="flex:1 1 360px"><p class="eyebrow">E-commerce SEO</p><h2>Get your products found on Google and AI shopping answers.</h2>
<p class="lead">A store nobody finds sells nothing. Every BrandU store ships with product SEO, so customers searching for what you sell can land on your product page.</p></div>
<div style="flex:1 1 420px;display:flex;flex-direction:column;gap:12px">
{''.join(f'<div class="okrow" style="border-color:#3A3A36"><span>{x}</span><b style="color:var(--lime)">✓</b></div>' for x in ['Product and category pages written for search', 'Product schema with price, stock and reviews', 'Google Merchant Center &amp; Google Shopping', 'Fast pages that pass Core Web Vitals', 'Clear product facts that AI assistants can quote'])}
</div></div></section>

<section class="sec"><div class="wrap">
<h2 class="sr" style="margin-bottom:16px">Who we build online stores for</h2>
<p class="lead sr" style="margin-bottom:32px">Tamil Nadu businesses ready to sell beyond their street.</p>
<div class="row">{''.join(f'<div class="card sr" style="padding:22px 26px"><h3 style="font-size:22px">{x}</h3></div>' for x in ['Sarees &amp; fashion', 'Jewellery', 'Sweets, snacks &amp; food', 'Handicrafts &amp; home decor', 'Organic &amp; farm products', 'Electronics &amp; accessories', 'Beauty &amp; wellness', 'Books &amp; stationery'])}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">Shopify, WooCommerce or custom: which is right for you?</h2>
<div class="row">
<div class="card sr"><span class="tag">SHOPIFY</span><h3>All-in-one platform</h3><p class="muted">Quick to launch and easy to run. Monthly platform fee and app costs grow as you add features.</p></div>
<div class="card sr"><span class="tag">WOOCOMMERCE</span><h3>WordPress-based</h3><p class="muted">Flexible and widely used. Needs regular updates and good hosting to stay fast and secure.</p></div>
<div class="card lime sr"><span class="tag">CUSTOM BY BRANDU</span><h3>Built for your brand</h3><p>Fastest pages, full control, no monthly platform fee. Best for brands that want to grow without limits.</p></div>
</div>
<p class="muted sr" style="margin-top:16px">Not sure? We recommend the right option on a free call, based on your products, budget and growth plans.</p>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">How we launch your online store</h2>
<div class="row">
<div class="step sr"><b>01</b><h3>Plan</h3><p>Products, payments, shipping and the right platform, agreed on a free call.</p></div>
<div class="step sr"><b>02</b><h3>Design</h3><p>Store design, home, category and product pages built around your brand.</p></div>
<div class="step sr"><b>03</b><h3>Set up</h3><p>Products added, payment gateway and shipping connected, test orders placed.</p></div>
<div class="step ink sr"><b>04</b><h3>Launch &amp; sell</h3><p>Go live, submit to Google, and start promoting. We train you to manage orders.</p></div>
</div></div></section>
{WHY}
{audit_block('Ready to sell online? Get a free store plan.', 'E-commerce website')}
{faq_html(ec_faqs, 'E-commerce website questions')}
"""
page('/ecommerce-website-development/', 'E-commerce Website Development in Chennai | BrandU',
     'E-commerce website development in Tamil Nadu: online stores with UPI, card and COD payments, shipping across India, WhatsApp order alerts and product SEO.',
     ec, [faq_schema(ec_faqs), {"@type": "Service", "name": "E-commerce website development", "serviceType": "E-commerce website development", "provider": {"@id": DOMAIN + "/#org"}, "areaServed": ["Tamil Nadu", "India"]}],
     [('/', 'Home'), ('/ecommerce-website-development/', 'E-commerce website development')], '/ecommerce-website-development/')

# ---------------- FREE AUDIT ----------------
audit = f'''
<section class="sec"><div class="wrap"><div class="audit">
<div><p class="eyebrow" style="color:var(--ink)">Free website &amp; SEO audit</p>
<h1 style="font-size:clamp(40px,5.6vw,76px)">Find out what's costing you customers.</h1>
<p style="margin-top:20px;font-size:17px;max-width:480px">Share your website or Google Maps link. Within 48 hours you get a free audit on WhatsApp covering your website, Google ranking, Google Maps listing and AI visibility, with the exact fixes.</p>
<ul style="margin-top:24px;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px;font-weight:600"><li>✓ No cost, no obligation</li><li>✓ Website speed &amp; mobile check</li><li>✓ Google &amp; Maps visibility</li><li>✓ ChatGPT &amp; AI answer visibility</li></ul></div>
<form class="form lead-form" id="audit-form" style="position:relative">
<label>Your name<input name="name" type="text" autocomplete="name" required placeholder="Name"></label>
<label>Business name<input name="business" type="text" autocomplete="organization" required placeholder="Business"></label>
<label>Website or Google Maps link<input name="link" type="text" inputmode="url" placeholder="https://"></label>
<label>Interested in<select name="service"><option>Website design</option><option>E-commerce website</option><option>SEO, AEO &amp; GEO</option><option>App development or CRM</option><option>Not sure yet</option></select></label>
<label>WhatsApp number<input name="phone" type="tel" autocomplete="tel" required placeholder="+91"></label>
<input type="text" name="website_url" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;height:0;width:0;opacity:0">
<button class="btn btn-ink" type="submit">Send on WhatsApp →</button>
<p class="note">Opens WhatsApp with your details filled in. Prefer to call? <a data-tel href="#">Call us</a>.</p>
</form>
</div></div></section>
'''
page('/free-website-audit/', 'Free Website & SEO Audit for Your Business | BrandU',
     'Get a free audit of your website, Google ranking, Google Maps listing and AI visibility in 48 hours on WhatsApp. For businesses across Tamil Nadu.',
     audit, None, [('/', 'Home'), ('/free-website-audit/', 'Free website audit')], '/free-website-audit/')

# ---------------- PRIVACY ----------------
priv = '''
<section class="sec"><div class="wrap prose">
<h1 style="font-size:clamp(40px,5vw,64px)">Privacy policy</h1>
<p style="margin-top:16px">Last updated: 9 December 2026</p>
<h2>What we collect</h2><p>When you use our free audit form, we receive the details you enter: your name, business name, website or Google link, the service you are interested in and your phone number.</p>
<h2>How we use it</h2><p>We use these details only to prepare your audit, reply to your enquiry and, if you become a client, deliver our services. We do not sell your data.</p>
<h2>Analytics</h2><p>We may use privacy-friendly analytics to understand how visitors use this website. These do not identify you personally.</p>
<h2>Your choices</h2><p>To have your details removed, message us on WhatsApp or email <a data-mail href="#">hello@brandu.co.in</a>.</p>
<h2>Saved enquiries</h2><p>Details you submit through our website forms are also stored securely in our customer system so we can follow up. Only the BrandU team can see them.</p>
<h2>Contact</h2><p>BrandU, Chennai, Tamil Nadu, India. Phone / WhatsApp: +91 99410 34335.</p>
</div></section>'''
page('/privacy/', 'Privacy Policy | BrandU', 'How BrandU handles the details you share through our website and WhatsApp.', priv)

# ---------------- 404 ----------------
nf = '''<section class="sec"><div class="wrap" style="text-align:center"><h1>Page not found.</h1><p class="lead" style="margin:24px auto 0">The page you're looking for has moved or doesn't exist.</p><div class="ctas" style="justify-content:center"><a class="btn btn-ink" href="/">Go to home</a><a class="btn" href="/free-website-audit/">Get a free audit</a></div></div></section>'''
page('/404.html', 'Page not found | BrandU', 'This page could not be found.', nf)

# ---------------- BLOG ----------------
def article(slug, title, desc, h1, lead, body_html, faqs, date='2026-12-09'):
    path = f'/blog/{slug}/'
    html = f'''<article class="wrap" style="max-width:820px;padding-top:clamp(40px,6vw,80px);padding-bottom:clamp(48px,7vw,88px)">
<p class="eyebrow"><a href="/blog/" style="text-decoration:none">BrandU blog</a> · {date[8:10]} Dec 2026 · 6 min read</p>
<h1 style="font-size:clamp(36px,5vw,64px)">{h1}</h1>
<p class="lead">{lead}</p>
<div class="prose post" style="margin-top:32px">{body_html}</div>
</article>
{audit_block('Want this done for your business?')}
{faq_html(faqs, 'Quick answers')}'''
    page(path, title, desc, html, [faq_schema(faqs), {"@type": "BlogPosting", "headline": h1, "description": desc, "datePublished": date, "dateModified": date,
         "author": {"@id": DOMAIN + "/#org"}, "publisher": {"@id": DOMAIN + "/#org"}, "mainEntityOfPage": DOMAIN + path, "image": DOMAIN + "/assets/og.png", "inLanguage": "en-IN"}],
         [('/', 'Home'), ('/blog/', 'Blog'), (path, h1)], '/blog/')
    return (path, h1, lead)

posts = []

posts.append(article('website-cost-chennai',
 'Website Cost in Chennai (2026): What You Should Pay | BrandU',
 'How much does a business website cost in Chennai in 2026? What changes the price, what must be included, hidden costs to avoid, and BrandU pricing.',
 'How much does a website cost in Chennai in 2026?',
 'Short answer: a good 5-page business website for a Chennai small business costs from about ₹15,000 one-time with BrandU. The real question is what is included, and what you will keep paying for later.',
 '''<h2>Quick answer</h2>
<p>For a local business in Chennai, a custom 5-page website with mobile design, WhatsApp and call buttons, basic SEO and a Google Business Profile setup costs <b>₹15,000 one-time</b> with BrandU. Online stores, booking systems and CRMs cost more because they need payments, logins and a database.</p>
<h2>What changes the price of a website</h2>
<ul>
<li><b>Number of pages.</b> A 5-page site (Home, About, Services, Work, Contact) covers most local businesses. Every extra service or area page adds writing and design time.</li>
<li><b>Custom design vs template.</b> A template is cheaper but looks like thousands of other sites. A custom design matches your brand and is built around how your customers decide.</li>
<li><b>Features.</b> Online payments (UPI, cards), booking calendars, customer logins, product catalogues and CRMs add real development work.</li>
<li><b>Content.</b> If you already have photos and text, it is faster. If you need copywriting or a photo/video shoot, add that cost.</li>
<li><b>SEO work.</b> A basic SEO setup is part of a good build. Ranking on Google for competitive searches is ongoing monthly work, priced separately.</li>
</ul>
<h2>What every business website must include</h2>
<ul>
<li>Fast loading on mobile data (most of your visitors are on phones)</li>
<li>One-tap WhatsApp and call buttons on every page</li>
<li>An enquiry form that saves leads, not just sends an email</li>
<li>Page titles, descriptions and schema markup so Google and AI assistants understand your business</li>
<li>HTTPS security and a domain registered in <b>your</b> name</li>
<li>Google Business Profile setup, so you can appear on Google Maps</li>
</ul>
<h2>Hidden costs to ask about before you pay</h2>
<ul>
<li><b>Domain ownership.</b> If the agency registers the domain in their name, you do not own your website address. Always ask for it in your name.</li>
<li><b>Yearly renewals.</b> Ask the renewal price for domain and hosting, not just the first-year price.</li>
<li><b>Edit charges.</b> Some agencies charge for every small text or price change. Ask what is included.</li>
<li><b>Lock-in.</b> Ask whether you get the full website files if you leave.</li>
</ul>
<h2>BrandU website pricing</h2>
<ul>
<li><b>Website: ₹15,000 one-time.</b> Custom 5-page website, Google Business Profile setup, WhatsApp and enquiry form, domain and hosting for the first year.</li>
<li><b>Growth: ₹60,000 per year.</b> The website plus 12 months of SEO, AEO and GEO, area pages, monthly content, a lead CRM and a monthly report.</li>
<li><b>E-commerce, apps and custom CRM:</b> quoted after a free call, based on your products and features.</li>
</ul>
<p>See the full details on our <a href="/website-design/">website design page</a> or <a href="/#pricing">pricing</a>.</p>''',
 [("How much does a basic business website cost in Chennai?", "With BrandU, a custom 5-page business website costs ₹15,000 one-time, including mobile design, WhatsApp and call buttons, basic SEO, Google Business Profile setup, and domain and hosting for the first year."),
  ("Is a ₹5,000 website worth it?", "Very cheap websites are usually templates with no SEO setup, slow loading and the domain in the agency's name. Check what is included and who owns the domain before you pay."),
  ("How long does it take to build a website?", "Most BrandU business websites go live in 7 days once your logo, photos and service details are ready."),
  ("Do I need to pay every year?", "The website itself is one-time. Domain and hosting renew yearly after the first year, and SEO is an optional monthly or yearly service.")]))

posts.append(article('google-maps-top-3-chennai',
 'How to Rank in the Google Maps Top 3 in Chennai: Checklist | BrandU',
 'A practical checklist to get your Chennai business into the Google Maps top 3: Google Business Profile setup, reviews, photos, website signals and what to avoid.',
 'How to get your Chennai business into the Google Maps top 3',
 'Most customers who search "near me" call one of the first three businesses on Google Maps. Here is the practical checklist we use to get local businesses there.',
 '''<h2>Quick answer</h2>
<p>Google ranks Maps results on three things: <b>relevance</b> (does your profile match the search), <b>distance</b> (how close you are to the searcher) and <b>prominence</b> (reviews, activity and how well-known you are online). You cannot change your distance, so win on the other two.</p>
<h2>1. Set up your Google Business Profile correctly</h2>
<ul>
<li>Use your <b>real business name</b> only. Adding keywords like "Best Interior Designer Chennai" to the name can get your profile suspended.</li>
<li>Pick the most specific <b>primary category</b> (for example "Interior designer", not "Designer"), then add 2–4 secondary categories.</li>
<li>Add your exact address, or hide it and set service areas if you visit customers.</li>
<li>Add phone, website, opening hours and every service you offer, with a short description for each.</li>
</ul>
<h2>2. Get reviews every month</h2>
<ul>
<li>Ask every happy customer, the same day the job is done, with a direct review link on WhatsApp.</li>
<li>Steady reviews every month beat a burst of 20 in one week.</li>
<li>Reply to every review, good or bad, politely and within a few days.</li>
<li>Never buy reviews or ask staff to post them. Google removes them and can suspend the profile.</li>
</ul>
<h2>3. Keep the profile active</h2>
<ul>
<li>Upload real photos of your work, team and shop front every month.</li>
<li>Post an update or offer every week or two.</li>
<li>Answer questions in the Q&amp;A section yourself.</li>
</ul>
<h2>4. Make your website back it up</h2>
<ul>
<li>Use the <b>same name, address and phone</b> on your website as on Google, character for character.</li>
<li>Have a page for each main service, and pages for the areas you serve.</li>
<li>Add LocalBusiness schema markup so Google can read your details.</li>
<li>Make sure the site loads fast on mobile and has a tap-to-call button.</li>
</ul>
<h2>5. Get listed on trusted local directories</h2>
<p>List your business with the same name, address and phone on Justdial, Sulekha, IndiaMART and your industry's directories. Consistent details across the web increase Google's trust in your profile.</p>
<h2>How long does it take?</h2>
<p>Profile fixes can show results in a few weeks. Competitive categories in busy areas usually take 2–4 months of steady reviews and activity.</p>
<p>Want us to check your profile? Get a <a href="/free-website-audit/">free audit</a>, or see our <a href="/seo-aeo-geo/">SEO, AEO &amp; GEO services</a>.</p>''',
 [("How do I get my business in the Google Maps top 3?", "Set up your Google Business Profile with the right category and services, collect genuine reviews every month, post photos and updates regularly, keep your name, address and phone the same everywhere, and back it with a fast website with service and area pages."),
  ("Can I add keywords to my business name on Google?", "No. Your Google Business Profile name must match your real business name. Adding keywords can get the profile suspended."),
  ("How many reviews do I need to rank?", "There is no fixed number. Aim to get a few genuine reviews every month and to have more recent reviews than the businesses currently in the top 3 for your search."),
  ("Do I need a website to rank on Google Maps?", "You can appear without one, but a website with matching details, service pages and schema markup makes your profile stronger and turns more searches into calls.")]))

blog_cards = ''.join(f'<a class="card sr" href="{p}"><span class="tag">ARTICLE</span><h3>{h}</h3><p class="muted">{l}</p><span class="more">Read →</span></a>' for p, h, l in posts)
page('/blog/', 'Website, SEO & Google Maps Tips for Chennai Businesses | BrandU Blog',
     'Practical guides on website costs, Google Maps ranking, SEO, AEO and GEO for small businesses in Chennai and Tamil Nadu.',
     f'''<section class="wrap" style="padding-top:clamp(40px,6vw,80px);padding-bottom:clamp(48px,7vw,88px)">
<p class="eyebrow">BrandU blog</p><h1 style="font-size:clamp(40px,6vw,80px)">Guides for getting more customers online</h1>
<p class="lead">Straight answers on websites, Google Maps, SEO and AI search for Chennai and Tamil Nadu businesses.</p>
<div class="row" style="margin-top:40px">{blog_cards}</div></section>''',
     None, [('/', 'Home'), ('/blog/', 'Blog')], '/blog/')

# ---------------- INDUSTRY LANDING PAGES ----------------
def industry(path, title, desc, eyebrow, h1, lead, quick, problems, solution_cards, flow, faqs, service, crumb):
    prob = ''.join(f'<div class="card sr"><h3 style="font-size:22px">{t}</h3><p class="muted">{d}</p></div>' for t, d in problems)
    sol = ''.join(f'<div class="card {cls} sr"><span class="tag">{tag}</span><h3>{t}</h3><p class="{"muted" if cls != "lime" else ""}">{d}</p></div>' for cls, tag, t, d in solution_cards)
    fl = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in flow)
    body = hero(eyebrow, h1, lead, quick, '<a class="btn btn-ink" href="#get-audit">Get a free audit →</a><a class="btn" data-wa="Hi BrandU, I want a website for my business." href="/free-website-audit/">WhatsApp us</a>')
    body += f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">Why you are losing customers today</h2>
<div class="row">{prob}</div></div></section>
<section class="sec dark"><div class="wrap">
<p class="eyebrow">What we build for you</p>
<h2 style="margin-bottom:32px;max-width:820px">Everything to turn searches into {dict(Clinics='patients').get(crumb, 'booked jobs')}.</h2>
<div class="row">{sol}</div></div></section>
<section class="sec"><div class="wrap">
<h2 class="sr" style="margin-bottom:32px">How a new customer reaches you</h2>
<ol class="flow">{fl}</ol></div></section>
<section class="sec dark" style="padding-top:clamp(48px,7vw,88px);padding-bottom:clamp(48px,7vw,88px)"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:32px;align-items:center;justify-content:space-between">
<div style="flex:1 1 420px"><h2 style="font-size:clamp(28px,3.6vw,46px)">Website from ₹15,000. Growth plan ₹60,000 per year.</h2>
<p class="lead">Growth includes the website, 12 months of SEO, AEO and GEO, Google Maps work, and a lead CRM.</p></div>
<a class="btn btn-lime" href="/#pricing">See full pricing</a></div></section>
<div id="get-audit"></div>
{WHY}
{audit_block('Get a free audit for your business.', service)}
{faq_html(faqs, 'Questions business owners ask')}'''
    page(path, title, desc, body, [faq_schema(faqs), {"@type": "Service", "name": title.split(' | ')[0], "serviceType": "Website design and local SEO", "provider": {"@id": DOMAIN + "/#org"}, "areaServed": ["Chennai", "Tamil Nadu"]}],
         [('/', 'Home'), (path, crumb)], None)

industry('/websites-for-clinics/',
 'Website & Google Maps SEO for Clinics in Chennai | BrandU',
 'Websites, online appointment booking and Google Maps SEO for dental, physio, skin and diagnostic clinics in Chennai and Tamil Nadu. Free clinic audit.',
 'For dental, physio, skin &amp; diagnostic clinics',
 'More patients from <span class="hl">Google</span>, not just walk-ins.',
 'Patients search "dentist near me" and book whoever looks trustworthy first. We build clinic websites with online appointment booking, and get your clinic into the Google Maps top results in your area.',
 'BrandU builds websites for clinics in Chennai: a fast mobile website with doctor profiles, treatments, online appointment requests and WhatsApp booking, plus Google Business Profile and local SEO so the clinic ranks on Google Maps for searches like "dentist near me". Clinic websites start at ₹15,000.',
 [('Patients pick the clinic in the Maps top 3', 'Most "near me" searches end with a call to one of the first three clinics on Google Maps. If you are not there, patients never see you.'),
  ('No website, or one that looks old', 'Patients check doctor qualifications, treatments and reviews before they book. A missing or outdated site loses that trust.'),
  ('Enquiries get lost', 'Calls during consultations go unanswered and WhatsApp messages get buried. Every missed enquiry is a patient who books elsewhere.')],
 [('', 'WEBSITE', 'Clinic website', 'Doctor profiles with qualifications, every treatment on its own page, clinic photos, timings, location map and tap-to-call.'),
  ('lime', 'BOOKING', 'Appointment requests', 'Patients choose a treatment, date and time online or on WhatsApp. Requests land in your CRM with a follow-up reminder.'),
  ('ink', 'GOOGLE MAPS', 'Local SEO', 'Google Business Profile optimisation, review collection, treatment and area pages, and schema so Google understands your clinic.')],
 [('Search', 'A patient searches "dentist near me" or "physiotherapy Ambattur".'),
  ('Find', 'Your clinic shows on Google Maps with good reviews and a website.'),
  ('Trust', 'They see your doctors, treatments, photos and timings.'),
  ('Book', 'They tap WhatsApp or request an appointment in one step.'),
  ('Follow up', 'The request lands in your CRM, so the front desk calls back on time.')],
 [("How much does a clinic website cost?", "A clinic website with doctor profiles, treatment pages and WhatsApp booking starts at ₹15,000 one-time with BrandU. The Growth plan at ₹60,000 per year adds 12 months of SEO, Google Maps work and a lead CRM."),
  ("Can patients book appointments online?", "Yes. Patients can request an appointment by choosing a treatment, date and time, or book through WhatsApp. Requests go to your CRM so your front desk can confirm them."),
  ("Will my clinic show up on Google Maps?", "We optimise your Google Business Profile, help you collect genuine patient reviews and build area pages. Clinics usually see Maps improvements within weeks, with competitive areas taking a few months."),
  ("Do you follow medical advertising rules?", "Yes. We write factual content about your doctors and treatments without guaranteed-cure claims or misleading before-and-after promises.")],
 'Website design', 'Clinics')

industry('/websites-for-home-services/',
 'Website & Google Maps SEO for Home Service Businesses in Chennai | BrandU',
 'Websites and Google Maps SEO for AC service, RO service, pest control, electrical, CCTV and home automation businesses in Chennai. Get more calls. Free audit.',
 'For AC, RO, pest control, electrical, CCTV &amp; home automation',
 'Be the one they <span class="hl">call first</span>.',
 'When an AC stops working or the RO leaks, customers search Google and call the first business they see. We make sure that is you, in every area you serve.',
 'BrandU builds websites and runs Google Maps SEO for home service businesses in Chennai, such as AC service, RO service, pest control, electricians, CCTV installers and home automation companies. Each site gets area pages, tap-to-call and WhatsApp buttons, and a CRM to track every job enquiry. Websites start at ₹15,000.',
 [('Urgent customers call the first result', 'Home service searches are urgent. People call whoever is on top of Google Maps, often within minutes.'),
  ('You serve many areas, but rank in none', 'Without a page for each area you serve, Google does not know you cover Anna Nagar, Ambattur or Velachery.'),
  ('Calls and WhatsApps get missed', 'On a job site you miss calls. Without a list of enquiries, follow-ups and repeat AMC customers slip away.')],
 [('', 'WEBSITE', 'Service website', 'Every service on its own page, prices or starting prices, brands you handle, photos of real jobs, and one-tap call and WhatsApp.'),
  ('lime', 'AREA PAGES', 'Rank in every area', 'Pages like "AC service in Anna Nagar" for each area you cover, so you show up where your customers are.'),
  ('ink', 'CRM', 'Never miss a job', 'Every enquiry saved with phone, area and service. Follow-up reminders and a list of AMC customers to call for renewals.')],
 [('Breakdown', "A customer's AC, RO or wiring fails at home."),
  ('Search', 'They search "AC service near me" or "RO service Ambattur".'),
  ('Top 3', 'Your business shows on Google Maps with recent reviews.'),
  ('Call', 'They tap call or WhatsApp straight from Google or your site.'),
  ('Repeat', 'The job is saved in your CRM for AMC and repeat service reminders.')],
 [("How much does a website for a service business cost?", "A service business website with service pages, area pages, call and WhatsApp buttons starts at ₹15,000 one-time. The Growth plan at ₹60,000 per year adds 12 months of SEO, Google Maps work and a lead CRM."),
  ("Can you help me rank in multiple areas of Chennai?", "Yes. We create a page for each area you serve and set your Google Business Profile service areas, so you can show up in searches across Chennai."),
  ("I get most work from WhatsApp. Do I still need a website?", "Yes. WhatsApp keeps existing customers, but new customers find you on Google. A website with reviews and area pages makes Google show you to people who have never heard of you."),
  ("Can I track AMC customers?", "Yes. The BrandU CRM keeps every customer with their service and dates, so you can remind them when an AMC or service is due.")],
 'Website design', 'Home services')
