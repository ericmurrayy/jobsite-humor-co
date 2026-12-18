#!/usr/bin/env python3
"""Builds the Jobsite Humor Co. static site (GitHub Pages) from products.json.

Usage: python3 build.py OUT_DIR [--rf ZAZZLE_REFERRAL_ID]
Every product links to its Zazzle page; with --rf the link carries the referral id.
"""
import html, json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ericmurrayy.github.io/jobsite-humor-co/"
STORE = "https://www.zazzle.com/store/jobsitehumorco/products"
INDEXNOW_KEY = "6f3a9d1c2b7e4a5f8c0d1e2f3a4b5c6d"
TODAY = datetime.date.today().isoformat()

TRADES = {
 "electrician": dict(name="Electricians", one="electrician", article="an",
   title="Funny Electrician Shirts and Gifts for Electricians",
   intro="Electricians spend their days fixing what someone else swore was fine. These shirts are written for that crowd: panel labels that lie, conduit that fights back, and the breaker that was definitely off.",
   tips=["Most electricians wear dark shirts on the job because they hide grime. Every design here is printed for black tees.",
         "Not sure of their size? Check a shirt they already wear a lot and match the chest width. Work shirts are often bought one size up for reach.",
         "Pair a shirt with a small practical gift, like a quality non-contact voltage tester or a magnetic wristband, and it lands well at a crew party."]),
 "plumber": dict(name="Plumbers", one="plumber",
   title="Funny Plumber Shirts and Gifts for Plumbers",
   intro="Plumbers see the parts of a house nobody else wants to. These shirts keep it clean while making the point: every clog has a story, and the pipes always talk.",
   tips=["Plumbers go through shirts fast. A funny one they can wear to the supply house gets more use than a dress shirt ever will.",
         "If the gift is for an apprentice, a joke shirt plus a decent pair of knee pads is a welcome combo.",
         "Designs are printed for dark tees, which survive crawlspaces better."]),
 "hvac": dict(name="HVAC Techs", one="HVAC tech", article="an",
   title="Funny HVAC Shirts and Gifts for HVAC Technicians",
   intro="HVAC techs work in the hottest attics and the coldest crawlspaces, usually on the worst day of the year. These shirts are for people who can hear what the ductwork is saying.",
   tips=["Peak season is brutal. A shirt that makes the crew laugh on a 110 degree attic day is worth more than it costs.",
         "For a company gift, one design across the whole team works as an unofficial crew shirt.",
         "All designs are made for dark shirts."]),
 "roofer": dict(name="Roofers", one="roofer",
   title="Funny Roofer Shirts and Gifts for Roofers",
   intro="Roofers have the best view and the steepest office. These shirts are about asphalt, pitch and working where gravity has opinions.",
   tips=["Roofers wear lighter fabrics in summer. On the Zazzle page you can usually switch the shirt style before you order.",
         "A roofing crew gift works well in multiples: pick one design and order it in everyone's size.",
         "Safety first in real life: the jokes are about gravity, the harness is not optional."]),
 "contractor": dict(name="General Contractors", one="contractor",
   title="Funny Contractor Shirts and Gifts for General Contractors",
   intro="General contractors translate between clients, crews and budgets all day. These shirts speak fluent change order.",
   tips=["Contractors wear these to the shop, the supply house and the weekend job. Keep it funny, not mean, and they will actually wear it.",
         "Good pairing: a shirt plus a solid tape measure or a nice notebook for estimates.",
         "Designs print on black tees."]),
 "carpenter": dict(name="Carpenters and Framers", one="carpenter or framer",
   title="Funny Carpenter and Framer Shirts",
   intro="Carpenters and framers live by square, level and plumb. These shirts are for people who measure twice and still distrust the level.",
   tips=["Framers often prefer a looser fit for swinging a hammer all day. Size up if in doubt.",
         "A shirt plus a speed square or a carpenter pencil pack makes an easy stocking gift.",
         "Every design is made for dark shirts."]),
 "drywall": dict(name="Drywallers", one="drywaller",
   title="Funny Drywall Shirts and Gifts for Drywallers",
   intro="Mud and tape hide a lot. Drywallers know exactly what is under there.",
   tips=["Drywall dust is hard on shirts, so a fun one for after work is the better gift.",
         "Pair it with a good mud pan or knife set if you want something practical too."]),
 "demo": dict(name="Demo Crews", one="demolition worker",
   title="Funny Demolition Shirts and Gifts for Demo Crews",
   intro="Demo day is everyone's favorite day. These shirts are for the crew that takes it down, carefully.",
   tips=["The joke is the joke. On a real job, call the engineer before you touch a wall you are not sure about.",
         "Demo shirts make great gifts for remodelers and house flippers too."]),
 "concrete": dict(name="Concrete Finishers", one="concrete finisher",
   title="Funny Concrete Shirts and Gifts for Concrete Finishers",
   intro="Concrete waits for no one. These shirts are for finishers racing the set time after the truck leaves.",
   tips=["Concrete crews work early. A shirt is an easy gift for the person who is up at 4 AM for a pour.",
         "Designs are printed for dark shirts."]),
 "painter": dict(name="Painters", one="painter",
   title="Funny Painter Shirts and Gifts for House Painters",
   intro="Cutting in without tape is a skill. So is surviving small talk. This one is for painters who are better at the first.",
   tips=["Painters tend to wear white on the job, so a dark joke shirt is the off-the-clock favorite.",
         "Pair it with a quality angled brush and you have a gift they will use."]),
 "tile": dict(name="Tile Setters", one="tile setter",
   title="Funny Tile Setter Shirts and Gifts for Tile Installers",
   intro="Tile setters care about spacing more than most people care about anything. This shirt respects that.",
   tips=["Knee pads and a tile shirt make an easy combo gift.",
         "Designs are made for dark tees."]),
 "mechanic": dict(name="Mechanics", one="mechanic",
   title="Funny Mechanic Shirts and Gifts for Mechanics",
   intro="Every mechanic has said it: that noise is not in the estimate. Now they can wear it.",
   tips=["Mechanics love a shop shirt. Dark colors hide grease, and every design here is printed for black tees.",
         "Good for auto techs, diesel techs and the friend who fixes everyone's car for free."]),
 "lawn": dict(name="Lawn Care Pros", one="lawn care pro",
   title="Funny Lawn Care Shirts and Gifts for Landscapers",
   intro="For the crew whose office has stripes and gets mowed every week.",
   tips=["Lawn crews work in the sun, so pick a lighter shirt style on Zazzle if they will wear it on the job.",
         "A good gift for landscaping business owners and the neighbor with the perfect lawn."]),
}

GUIDES = {
 "christmas-gifts-for-contractors": dict(
   title="Christmas Gifts for Contractors and Tradespeople",
   h1="Christmas gifts for contractors and tradespeople",
   intro="Buying for someone in the trades is hard. They already own the tools they like, and they are picky about the ones they don't. A funny shirt about their own trade is one of the few gifts that is easy to get right. Here is every design in the shop, grouped by trade.",
   tips=["Order early: Zazzle prints each shirt to order, so check the delivery date on the product page before you buy for a holiday.",
         "Buying for a crew? Pick one design and order it in each person's size. It doubles as a crew shirt.",
         "Every design is printed for dark shirts. Black is the default."]),
 "funny-construction-shirts": dict(
   title="Funny Construction Shirts for Every Trade",
   h1="Funny construction shirts for every trade",
   intro="Construction humor works best when it is specific. These shirts are written trade by trade, from electricians to concrete finishers, by people who know the jobsite jokes.",
   tips=["Every shirt is printed on demand by Zazzle and shipped by them.",
         "Designs are original slogans, checked so they are not copies of other sellers' shirts."]),
}

ROUNDUPS = {
 "funny-things-tradespeople-say": dict(
   title="Funny Things Tradespeople Say on the Job",
   h1="Funny things tradespeople say on the job",
   intro="Every trade has its own set of lines it hears and says all week: the estimate that was only a suggestion, the breaker that was definitely off, the wall that is probably not load-bearing. Here are six groups of them, each paired with an original shirt from the shop. Send one to the person who says it daily.",
   tips=["Every design is an original slogan printed on demand by Zazzle, who also handle checkout and shipping.",
         "Prices, sizes and delivery dates are shown on each Zazzle product page.",
         "The jokes are jokes. On a real job, check the breaker, call the engineer and read the estimate."],
   sections=[
     ("The estimate was a suggestion", "Anyone who has priced a job knows the sentence that starts with a small tweak and ends with a new number. Mechanics have their own version about the noise nobody mentioned.",
       ["I Speak Fluent Change Order", "Your Budget Was Fan Fiction", "That Noise Is Not in the Estimate"]),
     ("Allegedly", "Electricians and drywallers both work around things that were described one way and turned out to be another. The labels are optimistic and the mud keeps secrets.",
       ["The Breaker Was Off. Allegedly.", "\"Probably Kitchen\" Is Not a Circuit", "The Drywall Knows What You Did"]),
     ("It talks if you listen", "Plumbers and HVAC techs can often tell what is wrong from the sound alone, and it is rarely a good sound.",
       ["Your Pipes Are Telling On You", "Every Clog Has a Backstory", "I Hear Ductwork Complaining"]),
     ("Measure twice, trust nothing", "Carpenters, framers, tile setters and painters share one rule: check it again. The level, the diagonals and the spacing all get a second look.",
       ["My Level Has Trust Issues", "Square Enough Is Not a Measurement", "My Grout Lines Have Boundaries", "I Cut In Better Than I Fit In"]),
     ("Heights, heat and attics", "Roofers and HVAC crews work where the rest of us would rather not. The office view is great and the commute is a ladder.",
       ["I Work Where Gravity Gets Ideas", "My Desk Has a Steep Pitch", "Your Attic Is Where Hope Goes to Die", "My Timesheet Smells Like Asphalt"]),
     ("Finish what you started", "Concrete does not wait, lawn crews keep a weekly schedule, and demo day has opinions about walls. These are for the people who get it done.",
       ["I Finish What the Truck Started", "My Office Gets Mowed Weekly", "My Conduit Bends Before I Do", "Load-Bearing Is Just an Opinion"]),
   ]),
 "secret-santa-gifts-for-tradespeople": dict(
   title="Secret Santa Gifts for the Crew",
   h1="Secret Santa gifts for the crew",
   intro="The shop draw is done, you pulled a name, and you have no idea what a roofer wants. A funny shirt about their own trade is an easy pick: it is specific, it is wearable on the job, and it shows you were paying attention. Here are picks grouped by who you drew.",
   tips=["Zazzle prints each shirt to order, so check the delivery date on the product page before you buy for a gift exchange.",
         "Not sure of the size? Match the chest width of a shirt they already wear a lot. Work shirts are often bought one size up.",
         "Keep it friendly. A joke about the work lands better than a joke about the person.",
         "Every design is an original slogan, printed for dark shirts. Black is the default."],
   sections=[
     ("You drew the electrician", "Electricians have heard every panel joke, so go with the one that is true. Labels written by optimists and breakers that were definitely off are safe territory.",
       ["The Breaker Was Off. Allegedly.", "\"Probably Kitchen\" Is Not a Circuit", "My Conduit Bends Before I Do"]),
     ("You drew the plumber or the HVAC tech", "Both trades diagnose by sound and both spend time somewhere cramped. They will recognize themselves right away.",
       ["Your Pipes Are Telling On You", "Every Clog Has a Backstory", "I Hear Ductwork Complaining", "Your Attic Is Where Hope Goes to Die"]),
     ("You drew the roofer", "The office view is great and the commute is a ladder. Pick the one that matches their sense of humor about heights.",
       ["My Desk Has a Steep Pitch", "I Work Where Gravity Gets Ideas", "My Timesheet Smells Like Asphalt"]),
     ("You drew the boss or the estimator", "Anyone who prices jobs has heard the small tweak that is never small. Say it politely, on a shirt.",
       ["I Speak Fluent Change Order", "Your Budget Was Fan Fiction"]),
     ("You drew the carpenter, painter or tile setter", "Detail people. They check the level twice, cut in without tape and care about spacing more than anyone else on site.",
       ["My Level Has Trust Issues", "Square Enough Is Not a Measurement", "I Cut In Better Than I Fit In", "My Grout Lines Have Boundaries"]),
     ("You drew the drywaller, concrete finisher, demo hand, mechanic or lawn pro", "The crew that gets it done. One design each, so there is a pick for everyone left on the list.",
       ["The Drywall Knows What You Did", "I Finish What the Truck Started", "Load-Bearing Is Just an Opinion", "That Noise Is Not in the Estimate", "My Office Gets Mowed Weekly"]),
   ]),
}

def esc(s): return html.escape(s, quote=True)

def meta_desc(text, limit=155):
    """Meta description ending on a sentence, or failing that a whole word."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[:limit]
    if text[limit] != " " and " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    end = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    if end > 0:
        return cut[:end + 1]
    return cut.rstrip(",;:- ") + "\u2026"


def product_url(p, rf):
    u = "https://www.zazzle.com/%s-%s" % (p["slug"], p["id"])
    return u + ("?rf=" + rf if rf else "")

def img_url(p, size=648):
    return "https://rlv.zcache.com/%s-%s_k2gm8_%d.jpg" % (p["slug"], p["img"], size)

CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#f4efe6;color:#1d1a16}
a{color:inherit}.wrap{width:min(1120px,100% - 32px);margin-inline:auto}
header{background:#1d1a16;color:#f4efe6}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0;flex-wrap:wrap}
.logo{font-weight:900;letter-spacing:.02em;text-transform:uppercase;text-decoration:none;font-size:1.15rem}.logo span{color:#ff7a1a}
nav{display:flex;flex-wrap:wrap;justify-content:flex-start;gap:2px 16px}nav a{text-decoration:none;font-size:.95rem;opacity:.9;white-space:nowrap}nav a:hover{opacity:1;text-decoration:underline}
.hero{padding:56px 0 28px}.hero h1{font-size:clamp(2rem,5vw,3.4rem);line-height:1.02;font-weight:900;text-transform:uppercase;letter-spacing:-.01em}
.hero p{max-width:44em;margin-top:14px;color:#4c463d;font-size:1.1rem}.tape{display:inline-block;background:#ffcf3a;padding:2px 10px;font-weight:800;text-transform:uppercase;font-size:.8rem;letter-spacing:.06em;margin-bottom:14px}
h2{font-size:1.6rem;font-weight:900;text-transform:uppercase;margin:40px 0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:18px}
.card{background:#fff;border:2px solid #1d1a16;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:1/1;object-fit:cover;background:#ddd}.card .b{padding:12px 14px 16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{font-size:1.02rem;line-height:1.25}.card p{font-size:.9rem;color:#5a5348;flex:1}
.btn{display:inline-block;text-align:center;background:#ff7a1a;color:#1d1a16;font-weight:800;text-decoration:none;padding:10px 14px;border-radius:8px;border:2px solid #1d1a16}
.btn:hover{background:#ffcf3a}.cta{margin-top:18px;display:flex;flex-wrap:wrap;gap:10px}.btn.alt{background:#fff}.btn.alt:hover{background:#ffcf3a}.pills{display:flex;flex-wrap:wrap;gap:8px}.pills a{background:#fff;border:2px solid #1d1a16;border-radius:99px;padding:6px 12px;text-decoration:none;font-weight:600;font-size:.92rem}
.tips{background:#fff;border-left:6px solid #ff7a1a;padding:18px 22px;border-radius:8px;margin-top:24px}.tips li{margin:6px 0 6px 18px}
footer{margin-top:64px;background:#1d1a16;color:#cfc7b8;padding:28px 0;font-size:.9rem}footer a{color:#fff}
.note{font-size:.85rem;color:#6b6457;margin-top:10px}"""

def page(path, title, desc, body, jsonld, image=None, image_alt=None):
    depth = path.count("/")
    root = "../" * depth
    home = root or "./"
    canon = BASE + (path[:-len("index.html")] if path.endswith("index.html") else path)
    social = ""
    if image:
        social = (f'<meta property="og:image" content="{esc(image)}">'
                  f'<meta property="og:image:width" content="648"><meta property="og:image:height" content="648">'
                  f'<meta property="og:image:alt" content="{esc(image_alt or title)}">'
                  f'<meta name="twitter:card" content="summary">')
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}">{social}
<link rel="stylesheet" href="{root}style.css"><script type="application/ld+json">{json.dumps(jsonld)}</script></head><body>
<header><div class="wrap"><a class="logo" href="{home}">Jobsite <span>Humor</span> Co.</a><nav><a href="{root}gifts/christmas-gifts-for-contractors/">Gift guide</a><a href="{root}gifts/funny-construction-shirts/">Construction shirts</a><a href="{home}#trades">Shop by trade</a><a href="{STORE}">Zazzle store</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><p>Jobsite Humor Co. makes original shirts for people in the trades. Every shirt is printed and shipped by Zazzle; you check out on Zazzle, and returns follow Zazzle's policy.</p>
<p class="note">Links to Zazzle may earn this shop a royalty or referral fee. Prices, sizes and delivery dates are shown on Zazzle. <a href="{root}about.html">About</a> · <a href="{root}privacy.html">Privacy</a></p></div></footer></body></html>"""

def cards(items, rf):
    out = []
    for i, p in enumerate(items):
        lz = "lazy"
        out.append(f"""<article class="card"><a href="{product_url(p, rf)}" rel="sponsored noopener"><img loading="{lz}" src="{img_url(p)}" alt="{esc(p['title'])} t-shirt for {esc(TRADES[p['trade']]['one'])}s" width="648" height="648"></a>
<div class="b"><h3>{esc(p['title'])}</h3><p>{esc(p['blurb'])}</p><a class="btn" href="{product_url(p, rf)}" rel="sponsored noopener">See it on Zazzle</a></div></article>""")
    return '<div class="grid">' + "".join(out) + "</div>"

def itemlist(name, items, rf):
    return {"@context": "https://schema.org", "@type": "CollectionPage", "name": name,
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": product_url(p, None), "name": p["title"]} for i, p in enumerate(items)]}}

def trade_pills(root):
    return '<div class="pills">' + "".join(f'<a href="{root}gifts/{k}/">{esc(v["name"])}</a>' for k, v in TRADES.items()) + "</div>"

def guide_links(path, root):
    here = path[len("gifts/"):].split("/")[0] if path.startswith("gifts/") else None
    allg = {**GUIDES, **ROUNDUPS}
    parts = " \u00b7 ".join(f'<a href="{root}gifts/{k}/">{esc(allg[k]["title"])}</a>' for k in allg if k != here)
    return f'<p class="note">More gift guides: {parts}</p>'

def main():
    out = sys.argv[1]; rf = None
    if "--rf" in sys.argv: rf = sys.argv[sys.argv.index("--rf") + 1]
    raw = json.load(open(os.path.join(HERE, "products.json")))
    prods = [dict(id=a, slug=b, title=c, trade=d, img=e, blurb=f) for a, b, c, d, e, f in raw]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "style.css"), "w").write(CSS)
    urls = []
    def write(path, s):
        fp = os.path.join(out, path); os.makedirs(os.path.dirname(fp) or out, exist_ok=True)
        open(fp, "w").write(s); urls.append(BASE + (path[:-len("index.html")] if path.endswith("index.html") else path))
    # home
    body = f"""<section class="hero"><span class="tape">Original designs · printed by Zazzle</span><h1>Shirts for people who build things</h1>
<p>Funny, original t-shirts for electricians, plumbers, HVAC techs, roofers, contractors and every other trade. Written by people who know the jobsite, made to be worn on it.</p>
<p class="cta"><a class="btn" href="{STORE}" rel="sponsored noopener">Shop the Zazzle store</a> <a class="btn alt" href="#trades">Find your trade</a></p></section>
<h2 id="trades">Shop by trade</h2>{trade_pills('')}"""
    for k, v in TRADES.items():
        items = [p for p in prods if p["trade"] == k]
        if items: body += f'<h2><a href="gifts/{k}/">{esc(v["name"])}</a></h2>' + cards(items, rf)
    body += f'<div class="tips"><p><strong>Buying a gift?</strong> Read the <a href="gifts/christmas-gifts-for-contractors/">gift guide for contractors and tradespeople</a>, browse <a href="gifts/funny-things-tradespeople-say/">funny things tradespeople say on the job</a>, or pick a <a href="gifts/secret-santa-gifts-for-tradespeople/">Secret Santa gift for the crew</a>.</p></div>'
    write("index.html", page("index.html", "Funny Shirts for Tradespeople | Jobsite Humor Co.",
        "Original funny t-shirts for electricians, plumbers, HVAC techs, roofers, carpenters and contractors. Gifts for people in the trades.",
        body, itemlist("Jobsite Humor Co. shirts", prods, rf), img_url(prods[0]), f"{prods[0]['title']} t-shirt"))
    # trades
    for k, v in TRADES.items():
        items = [p for p in prods if p["trade"] == k]
        if not items: continue
        others = [p for p in prods if p["trade"] != k][:4]
        tips = "".join(f"<li>{esc(t)}</li>" for t in v["tips"])
        recipient = f"{v.get('article', 'a')} {v['one']}"
        body = f"""<section class="hero"><span class="tape">Gifts for {esc(v['name'])}</span><h1>{esc(v['title'])}</h1><p>{esc(v['intro'])}</p></section>
{cards(items, rf)}<div class="tips"><h3>Buying for {esc(recipient)}?</h3><ul>{tips}</ul></div>
<h2>More jobsite shirts</h2>{cards(others, rf)}<h2>Other trades</h2>{trade_pills('../../')}"""
        seo_name = v["name"].lower().replace("hvac", "HVAC")
        body += guide_links(f"gifts/{k}/", "../../")
        write(f"gifts/{k}/index.html", page(f"gifts/{k}/index.html", v["title"],
            meta_desc(f"Original funny shirts for {seo_name}. {v['intro']}"), body, itemlist(v["title"], items, rf),
            img_url(items[0]), f"{items[0]['title']} t-shirt"))
    # guides
    for k, g in GUIDES.items():
        tips = "".join(f"<li>{esc(t)}</li>" for t in g["tips"])
        body = f'<section class="hero"><span class="tape">Gift guide</span><h1>{esc(g["h1"])}</h1><p>{esc(g["intro"])}</p></section><div class="tips"><ul>{tips}</ul></div>'
        for tk, tv in TRADES.items():
            items = [p for p in prods if p["trade"] == tk]
            if items: body += f'<h2><a href="../{tk}/">For {esc(tv["name"])}</a></h2>' + cards(items, rf)
        body += guide_links(f"gifts/{k}/", "../../")
        write(f"gifts/{k}/index.html", page(f"gifts/{k}/index.html", g["title"], meta_desc(g["intro"]), body, itemlist(g["title"], prods, rf), img_url(prods[0]), f"{prods[0]['title']} t-shirt"))
    # roundups (sayings grouped by theme, each linking live products)
    by_title = {p["title"]: p for p in prods}
    for k, g in ROUNDUPS.items():
        tips = "".join(f"<li>{esc(t)}</li>" for t in g["tips"])
        body = f'<section class="hero"><span class="tape">Trade humor roundup</span><h1>{esc(g["h1"])}</h1><p>{esc(g["intro"])}</p></section><div class="tips"><ul>{tips}</ul></div>'
        used = []
        for head, text, titles in g["sections"]:
            items = [by_title[t] for t in titles]  # KeyError means a title is not in products.json
            used += items
            body += f"<h2>{esc(head)}</h2><p>{esc(text)}</p>" + cards(items, rf)
        body += '<h2>Shop by trade</h2>' + trade_pills("../../") + guide_links(f"gifts/{k}/", "../../")
        write(f"gifts/{k}/index.html", page(f"gifts/{k}/index.html", g["title"], meta_desc(g["intro"]), body, itemlist(g["title"], used, rf), img_url(used[0]), f"{used[0]['title']} t-shirt"))
    # about / privacy
    write("about.html", page("about.html", "About Jobsite Humor Co.", "Who makes Jobsite Humor Co. shirts and how ordering works.",
        """<section class="hero"><h1>About</h1><p>Jobsite Humor Co. is a small shop making original shirts about life in the trades. Every slogan is written in-house and checked so it is not a copy of another seller's design.</p>
<p>We don't print or ship anything ourselves. Every shirt is sold, printed and shipped by Zazzle, so your order, payment, delivery and any return are handled by Zazzle under their policies.</p></section>""", {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Jobsite Humor Co."}, img_url(prods[0]), f"{prods[0]['title']} t-shirt"))
    write("privacy.html", page("privacy.html", "Privacy | Jobsite Humor Co.", "Privacy notice for the Jobsite Humor Co. website.",
        """<section class="hero"><h1>Privacy</h1><p>This site sets no cookies and has no forms. It is hosted on GitHub Pages, which may log visits as described in GitHub's own privacy statement. Product images load from Zazzle's servers. When you click through to Zazzle, Zazzle's privacy policy applies.</p></section>""", {"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy"}, img_url(prods[0]), f"{prods[0]['title']} t-shirt"))
    # sitemap, robots, llms, indexnow
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    open(os.path.join(out, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    llms = "# Jobsite Humor Co.\n\n> Original funny t-shirts for people in the trades, sold and printed by Zazzle.\n\n" + "\n".join(
        f"- [{p['title']}]({product_url(p, None)}): shirt for {TRADES[p['trade']]['one']}s" for p in prods) + "\n"
    open(os.path.join(out, "llms.txt"), "w").write(llms)
    open(os.path.join(out, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    open(os.path.join(out, ".nojekyll"), "w").write("")
    print("\n".join(urls))

if __name__ == "__main__":
    main()
