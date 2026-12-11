import sys,os,json,html as H
root=sys.argv[1]
e=lambda s:H.escape(str(s),quote=True)
CITIES=json.load(open(os.path.join(root,'src','cities.json')))
def short(n):
    p=n.split()
    return p[0]+' '+p[-1][0]+'.' if len(p)>1 else n
REVIEWS=json.load(open(os.path.join(root,'src','reviews.json')))
FAQS=json.load(open(os.path.join(root,'src','faqs.json')))
JOURNAL=json.load(open(os.path.join(root,'src','journal.json')))
DRAFT=False  # set False at launch to remove the draft banner
SITE="https://derekjopp.com"
SITEMAP=[]
def faqhtml(lst): return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in lst)
def faqld(lst): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in lst]}
def rev(r):
    meta=' &middot; '.join(x for x in [e(r['what']),e(r['src'])+(', '+e(r['when']) if r['when'] else '')] if x)
    return f'<figure class="rev"><div class="stars" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>{e(r["text"])}</blockquote><figcaption><b>{e(short(r["name"]))}</b><span>{meta}</span></figcaption></figure>'
REVLINKS='<p class="note">Reviews quoted from <a href="https://www.zillow.com/profile/Derek%20Jopp">Zillow</a> and Google. Some are shortened.</p>'
REGIONS=["West Metro","Minneapolis","St. Paul and East Metro","South Metro"]
RCOL={"West Metro":"#213E5E","Minneapolis":"#2E5279","St. Paul and East Metro":"#7A3533","South Metro":"#3B5B47"}
PHONE="952.484.1923"
# Contact email comes from the SITE_EMAIL environment variable (set in Cloudflare's build settings).
EMAIL=os.environ.get("SITE_EMAIL","")
EMAILHTML=f'<br><a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
HOMESEARCH="https://www.remax.com/real-estate-agents/derek-jopp-eden-prairie-mn/102380697"
NAV=[("buy.html","Buy"),(HOMESEARCH,"Search homes"),("sell.html","Sell"),("invest.html","Investors"),("neighborhoods.html","Neighborhoods"),("market.html","Market"),("journal.html","Journal"),("index.html#clients","Client perks"),("index.html#about","About")]
LOGO='<svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#213E5E"/><circle cx="20" cy="20" r="16" fill="none" stroke="#F5F1E8" stroke-width=".8"/><text x="20" y="26" text-anchor="middle" font-family="Playfair Display,Georgia,serif" font-weight="700" font-size="16" fill="#F5F1E8">JJ</text></svg>'
SEARCH="Interactive real estate website draft for a Twin Cities Realtor, styled to match a weekly newsletter. Pages cover buying, selling, city and neighborhood guides and a weekly market snapshot, with newsletter signup and contact forms. Warm paper background, navy and deep red accents, serif headlines."
SAMEAS=["https://www.linkedin.com/in/derekjopp","https://www.facebook.com/DerekJoppMinnesotaRealEstate","https://www.instagram.com/derekjopp_realestate/","https://x.com/DJrealestatemn","https://maps.google.com/?cid=2581054113725372018","https://www.zillow.com/profile/Derek%20Jopp","https://dereks-newsletter-b3d4db.beehiiv.com"]
AGENT={"@context":"https://schema.org","@type":"RealEstateAgent","@id":SITE+"/#agent","name":"Derek Jopp","url":SITE+"/","image":SITE+"/img/derek-jopp.jpg","logo":SITE+"/img/derek-jopp-logo.png","telephone":"+1-952-484-1923","email":EMAIL,
 "description":"Twin Cities Realtor with RE/MAX Results, based in Eden Prairie, MN, helping buyers, sellers and rental property investors since 2012. Author of The Jopp Journal, a weekly Twin Cities newsletter.",
 "knowsAbout":["Residential real estate","Investment and rental property","Duplexes and small multifamily","First-time home buyers","Condos","Eden Prairie","Minnetonka","Chanhassen","Edina","Bloomington","Twin Cities housing market"],
 "address":{"@type":"PostalAddress","streetAddress":"11200 W 78th St","addressLocality":"Eden Prairie","addressRegion":"MN","postalCode":"55344","addressCountry":"US"},
 "areaServed":[{"@type":"City","name":c["name"]+", MN"} for c in CITIES],
 "parentOrganization":{"@type":"RealEstateAgent","name":"RE/MAX Results","url":"https://www.results.net"},
 "employee":{"@id":SITE+"/#derek"},
 "sameAs":SAMEAS}
PERSON={"@context":"https://schema.org","@type":"Person","@id":SITE+"/#derek","name":"Derek Jopp","jobTitle":"Realtor","url":SITE+"/","image":SITE+"/img/derek-jopp.jpg","telephone":"+1-952-484-1923","email":EMAIL,
 "worksFor":{"@type":"RealEstateAgent","name":"Team Steady at RE/MAX Results","url":"https://teamsteadyrealestate.com"},
 "alumniOf":{"@type":"CollegeOrUniversity","name":"University of St. Thomas"},
 "homeLocation":{"@type":"City","name":"Eden Prairie, MN"},
 "knowsAbout":["Twin Cities real estate","Rental property investing","Multifamily and apartment buildings","Commercial real estate"],
 "sameAs":SAMEAS}
MINIJ='''<section class="band minij"><div class="wrap"><div><h2>Get The Jopp Journal every Friday.</h2><p>The market in plain numbers, local spots and weekend plans. Free, one email a week.</p></div>
<form class="sub" data-sub novalidate><input type="email" placeholder="Your email address" aria-label="Email address" autocomplete="email"><button class="btn r" type="submit">Subscribe free</button><p class="msg" role="status" style="flex-basis:100%;margin:0"></p></form></div></section>'''
FOOT=f'''<footer class="band"><div class="wrap"><div>
<a class="brand" href="index.html"><svg width="32" height="32" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#F5F1E8"/><text x="20" y="26" text-anchor="middle" font-family="Playfair Display,Georgia,serif" font-weight="700" font-size="16" fill="#213E5E">JJ</text></svg>Derek Jopp, Realtor</a>
<p style="margin-top:10px">Call or text <a href="tel:9524841923">{PHONE}</a>{EMAILHTML}<br>11200 W 78th St, Eden Prairie, MN 55344</p></div>
<div><p><a href="buy.html">Buy</a> &middot; <a href="sell.html">Sell</a> &middot; <a href="invest.html">Investors</a> &middot; <a href="neighborhoods.html">Neighborhoods</a> &middot; <a href="market.html">Market</a> &middot; <a href="journal.html">The Jopp Journal</a></p>
<p>Reviews: <a href="https://www.zillow.com/profile/Derek%20Jopp">Zillow</a> &middot; <a href="https://share.google/uxrZoaL9y7lbweElI">Google</a></p>
<p>Follow: <a href="https://www.instagram.com/derekjopp_realestate/" rel="me">Instagram</a> &middot; <a href="https://www.facebook.com/DerekJoppMinnesotaRealEstate" rel="me">Facebook</a> &middot; <a href="https://www.linkedin.com/in/derekjopp" rel="me">LinkedIn</a> &middot; <a href="https://x.com/DJrealestatemn" rel="me">X</a> &middot; <a href="https://maps.google.com/?cid=2581054113725372018" rel="me">Google Business</a></p>
<div class="logos"><img src="img/team-steady-remax-results-light.png" alt="Team Steady at RE/MAX Results" width="420" height="28" style="max-width:100%;height:auto"></div><p>RE/MAX Results &middot; Team Steady</p><p>Each office independently owned and operated. Equal Housing Opportunity. <a href="privacy.html">Privacy policy</a></p></div></div></footer>'''
def ld(o):
    o={k:v for k,v in o.items() if v!=""}
    return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def wrap(fn,title,active,body,desc,extra_ld=None,journal=True,noindex=False):
    links=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") else ""}>{t}</a>' for h,t in NAV)
    ex=extra_ld if isinstance(extra_ld,list) else ([extra_ld] if extra_ld else [])
    lds=ld(AGENT)+ld(PERSON)+''.join(ld(x) for x in ex)
    path='/' if fn=='index.html' else '/'+fn[:-5]
    canon=SITE+path
    if not noindex: SITEMAP.append(canon)
    head=f'<link rel="canonical" href="{canon}">\n<meta property="og:type" content="website">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n<meta property="og:url" content="{canon}">\n<meta property="og:image" content="{SITE}/img/share-image.jpg">\n<meta name="twitter:card" content="summary_large_image">'+('\n<meta name="robots" content="noindex, follow">' if noindex else '')
    page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{head}
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
{lds}
</head>
<body>
{'<div class="draft"><b>Draft for review.</b> Nothing here is live yet.</div>' if DRAFT else ''}
<nav aria-label="Main"><div class="wrap">
<a class="brand" href="index.html" aria-label="Derek Jopp home"><img src="img/derek-jopp-logo.png" alt="Derek Jopp Real Estate" width="180" height="35"></a><img class="rmx" src="img/remax-results.png" alt="RE/MAX Results" width="130" height="12">
<div class="links">{links}<a class="btn p" href="index.html#contact">Let's talk</a></div>
</div></nav>
{body}
{MINIJ if journal else ''}
{FOOT}
<script src="site.js"></script>
</body>
</html>
'''
    open(os.path.join(root,fn),'w').write(page)
def card(c):
    col=RCOL[c["region"]];med=c["stats"][0][0] if c.get("stats") else ""
    return f'''<a class="hcard" href="{c["slug"]}.html" data-r="{e(c["region"])}">{('<div class="sw" style="background:#ddd url(img/'+c["photo"][0]+') center/cover"></div>') if c.get("photo") else '<div class="sw" style="background:linear-gradient(160deg,'+col+','+col+'cc 60%,#F5F1E8 170%)"></div>'}<div class="b"><h3>{e(c["name"])}</h3><p style="margin:0;color:var(--muted)">{e(c["lede"])}</p><dl><dt>Median price</dt><dd>{e(med)}</dd></dl><span class="more">Read the {e(c["name"])} guide</span></div></a>'''
def items(lst):
    return ''.join(f'<li><b>{e(n)}</b>{(" "+e(d)) if d else ""}</li>' for n,d in lst)
# city pages
for c in CITIES:
    n=c["name"]
    stats=''.join(f'<div class="stat"><div class="v">{e(v)}</div><div class="k">{e(k)}</div></div>' for v,k in c.get("stats",[]))
    hero=(f'<img class="cityphoto" src="img/{c["photo"][0]}" alt="{e(c["photo"][1])}" width="1600" height="1224">' if c.get("photo") else '<div class="badge" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></div>')
    parts=[f'''<header class="band phero"><div class="wrap"><div>
<p class="crumb"><a href="neighborhoods.html">Neighborhoods</a> / {e(c["region"])}</p>
<h1>Living in {e(n)}, MN</h1><p class="lede">{e(c["lede"])}</p>
<div class="ctas"><a class="btn p" href="#talk">Ask me about {e(n)}</a><a class="btn s" href="buy.html#alerts">Get {e(n)} listing alerts</a><a class="btn s" href="{HOMESEARCH}" target="_blank" rel="noopener">Search homes for sale</a></div></div>
{hero}</div></header>''']
    if stats: parts.append(f'<section class="band"><div class="wrap"><h2>The {e(n)} market at a glance</h2><div class="stats">{stats}</div><p class="note">Source: Minneapolis Area Realtors, data through October 2026. Last 12 months unless noted. I update these as new numbers come out.</p></div></section>')
    grid=[]
    if c.get("favs"): grid.append(f'<div class="card"><h3>My local favorites</h3><ul class="picks">{items(c["favs"])}</ul></div>')
    if c.get("todo"): grid.append(f'<div class="card"><h3>Things to do</h3><ul class="picks">{items(c["todo"])}</ul></div>')
    if c.get("hoods"): grid.append(f'<div class="card"><h3>Neighborhoods I know well</h3><ul class="picks">{items(c["hoods"])}</ul></div>')
    side=f'<div class="card"><h3>Schools</h3><p>{e(c["schools"])}</p>'+(f'<h3 style="margin-top:18px">Good to know</h3><ul class="picks">'+''.join(f'<li>{e(g)}</li>' for g in c["good"])+'</ul>' if c.get("good") else '')+'</div>'
    grid.append(side)
    parts.append(f'<section class="band tint"><div class="wrap cgrid">{"".join(grid)}</div></section>')
    if c.get("faqs"):
        hl="".join(f"<li>{e(h)}</li>" for h in c["housing"])
        parts.append(f'<section class="band"><div class="wrap"><h2>Living in {e(n)}: the details</h2><div class="cgrid"><div class="card"><h3>Commute</h3><p>{e(c["commute"])}</p><h3 style="margin-top:18px">Prices</h3><p>{e(c["price"])}</p></div><div class="card"><h3>Types of homes</h3><ul class="picks">{hl}</ul></div></div><div class="card take" style="margin-top:20px"><h3>My take</h3><p>{e(c["take"])}</p></div></div></section>')
        parts.append(f'<section class="band faq tint"><div class="wrap split"><div><h2>{e(n)} questions</h2><p>Quick answers to what people ask me most about {e(n)}.</p></div><div>{faqhtml(c["faqs"])}</div></div></section>')
    cr=[r for r in REVIEWS if r['city']==c['slug']]
    if cr: parts.append(f'<section class="band"><div class="wrap"><h2>What {e(n)} clients say</h2><div class="revs">{"".join(rev(r) for r in cr)}</div>{REVLINKS}</div></section>')
    others=[o for o in CITIES if o["region"]==c["region"] and o is not c][:3]
    parts.append(f'''<section class="band" id="talk"><div class="wrap split"><div><h2>Thinking about {e(n)}?</h2><p>Whether you're buying here, selling here, or just curious what your home is worth, I'm happy to talk it through. No pressure.</p><p>Call or text <a href="tel:9524841923">{PHONE}</a></p>
{"<p class='note'>Nearby guides: "+" &middot; ".join(f'<a href="{o["slug"]}.html">{e(o["name"])}</a>' for o in others)+"</p>" if others else ""}</div>
<form class="c" data-lead novalidate><label>Name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label><label>I'm interested in<select name="topic"><option>Buying in {e(n)}</option><option>Selling in {e(n)}</option><option>My home's value</option><option>Just a question</option></select></label>
<label class="full">Message<textarea name="message"></textarea></label><div class="full"><button class="btn p" type="submit">Send message</button></div><p class="cmsg" role="status"></p></form></div></section>''')
    place={"@context":"https://schema.org","@type":"WebPage","name":f"Living in {n}, MN: neighborhood guide","about":{"@type":"City","name":n,"containedInPlace":{"@type":"State","name":"Minnesota"}},"author":{"@type":"RealEstateAgent","name":"Derek Jopp"},
      "breadcrumb":{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Neighborhoods","item":"https://derekjopp.com/neighborhoods"},{"@type":"ListItem","position":2,"name":n,"item":f"https://derekjopp.com/{c['slug']}"}]}}
    wrap(c["slug"]+".html",f"Living in {n}, MN: Homes, Schools and Neighborhoods | Derek Jopp" if c.get("faqs") else f"Living in {n}, MN | Derek Jopp, Realtor","neighborhoods.html","\n".join(parts),f"{n}, MN guide from Realtor Derek Jopp: home prices, schools, commute, neighborhoods and local favorites. {c['lede']}",[place]+([faqld(c["faqs"])] if c.get("faqs") else []),noindex=c.get("noindex",False))
# hub
filt='<button type="button" data-f="all" aria-pressed="true">All areas</button>'+''.join(f'<button type="button" data-f="{e(r)}" aria-pressed="false">{e(r)}</button>' for r in REGIONS)
hub=f'''<header class="band phero"><div class="wrap"><div><h1>Twin Cities city and neighborhood guides</h1><p class="lede">The places I know, the spots I love, and what homes are actually selling for. Most of these picks first ran in The Jopp Journal.</p></div>
<div class="badge" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></div></div></header>
<section class="band"><div class="wrap"><div class="filter" role="group" aria-label="Filter by region">{filt}</div>
<div class="hgrid hg3" id="hgrid">{"".join(card(c) for c in CITIES)}</div>
<p class="note" style="margin-top:18px">Market figures: Minneapolis Area Realtors, data through October 2026.</p></div></section>
<script>{{const bs=[...document.querySelectorAll(".filter button")],cs=[...document.querySelectorAll("#hgrid .hcard")];bs.forEach(b=>b.addEventListener("click",()=>{{bs.forEach(x=>x.setAttribute("aria-pressed",x===b));cs.forEach(c=>c.hidden=!(b.dataset.f==="all"||c.dataset.r===b.dataset.f))}}))}}</script>'''
wrap("neighborhoods.html","Twin Cities Neighborhood Guides | Derek Jopp","neighborhoods.html",hub,"City and neighborhood guides for the Twin Cities from Realtor Derek Jopp: Eden Prairie, Edina, Minnetonka, Chanhassen, Minneapolis, St. Paul, Bloomington and more.")
# static pages
homecards=''.join(card(c).replace('class="hcard"','class="hood hcard"',1) for c in CITIES if c["region"] in ("West Metro",) or c["slug"] in ("minneapolis","st-paul","bloomington"))
def revs(pred): return '<div class="revs">'+''.join(rev(r) for r in REVIEWS if pred(r))+'</div>'+REVLINKS
PAGES=[("index.html","Derek Jopp | Twin Cities Realtor, RE/MAX Results in Eden Prairie",None,"Derek Jopp is a Twin Cities Realtor with RE/MAX Results in Eden Prairie, helping buyers, sellers and investors in Eden Prairie, Minnetonka, Edina, Minneapolis, St. Paul and across the metro. Author of The Jopp Journal.",None),
 ("buy.html","Buy a Home in the Twin Cities | Derek Jopp","buy.html","How buying a home works with Twin Cities Realtor Derek Jopp: costs, payments, buyer agent agreements and first-time buyer help.","buy"),
 ("sell.html","Sell Your Home in Eden Prairie and the West Metro | Derek Jopp","sell.html","Selling with Derek Jopp, RE/MAX Results: what it costs to sell, how commissions work now, current days on market and a free home value.","sell"),
 ("invest.html","Twin Cities Investment Property: Rentals, Multifamily and Commercial | Derek Jopp","invest.html","Derek Jopp helps investors buy and sell rental homes, duplexes, apartment buildings and commercial property in the Twin Cities, with rent comps, cap rates and cash flow analysis. He owns rentals himself.","invest"),
 ("market.html","Twin Cities Housing Market Today | Derek Jopp","market.html","The Twin Cities housing market in plain numbers: median price, days on market, inventory and what it means for buyers and sellers.",None),
 ("privacy.html","Privacy Policy | Derek Jopp",None,"How Derek Jopp's website handles the information you share.",None)]
for fn,title,active,desc,fk in PAGES:
    body=open(os.path.join(root,'src',fn.replace('.html','.body.html'))).read().replace('<!--HOODS-->',homecards).replace('<!--REVIEWS-->',''.join(rev(r) for r in REVIEWS if r['home'])+'</div>'+REVLINKS)
    body=body.replace('<!--FAQ-->',faqhtml(FAQS[fk]) if fk else '')
    body=body.replace('<!--SELLREV-->',revs(lambda r:r['what'].startswith('Sold'))).replace('<!--BUYREV-->',revs(lambda r:r['what'].startswith('Bought') or r['what']=='First-time buyer' or r['name']=='ZoAnn Marchant'))
    wrap(fn,title,active,body,desc,extra_ld=[faqld(FAQS[fk])] if fk else None,journal=(fn!="index.html"))
def jcard(j):
    secs="".join(f"<li>{e(x)}</li>" for x in j["sections"])
    return f'<article class="card issue"><p class="note" style="margin:0">{e(j["date"])} &middot; {e(j["issue"])}</p><h2 style="margin:.3em 0"><a href="{e(j["url"])}">{e(j["title"])}</a></h2><p>{e(j["summary"])}</p><ul class="picks">{secs}</ul><a class="more" href="{e(j["url"])}">Read the full issue</a></article>'
jbody=f'''<header class="band phero"><div class="wrap"><div><h1>The Jopp Journal</h1><p class="lede">A free Friday email about the Twin Cities: the housing market in plain numbers, local spots worth knowing and things to do this weekend. Here's every issue so far.</p></div><img class="cityphoto" src="img/share-image.jpg" alt="The Jopp Journal masthead" width="1200" height="630"></div></header>
<section class="band"><div class="wrap" style="max-width:820px;display:grid;gap:20px">{"".join(jcard(j) for j in JOURNAL)}</div></section>'''
jld={"@context":"https://schema.org","@type":"CollectionPage","name":"The Jopp Journal archive","author":{"@id":SITE+"/#derek"},"hasPart":[{"@type":"NewsArticle","headline":j["title"],"datePublished":j["iso"],"url":j["url"],"author":{"@type":"Person","name":"Derek Jopp"}} for j in JOURNAL]}
wrap("journal.html","The Jopp Journal: Weekly Twin Cities Newsletter | Derek Jopp","journal.html",jbody,"Every issue of The Jopp Journal, Derek Jopp's free weekly Twin Cities newsletter: the market in plain numbers, local spots and weekend plans.",jld)
open(os.path.join(root,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in SITEMAP)+'</urlset>\n')
open(os.path.join(root,'robots.txt'),'w').write('User-agent: *\nAllow: /\n\nSitemap: '+SITE+'/sitemap.xml\n')
print("built",len(SITEMAP),"indexed pages")
