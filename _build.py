# -*- coding: utf-8 -*-
import json, io, os
OUT = ""

REAL = {
"exterior_night":"ANWiy9Q0YxVlOtoPREz_yUYqcBPx2ajZRpscyUdynHasiHhS6IdRJWFOpll29dUCY02oifzTIliUDDN8inCIBVJSzLfkRZM0cEWVO0OZ_SXSyXf-iROijeapS8wWG6SMh_TKpm6ez4o",
"interior_warm":"ANWiy9ReT8ADd3Wv4F9jw_6W6P8_hzZjGfLjB8xE5xX67MUcYmx9Ogw7mXdoFy0WVWaW2eYZizrDUkaZyzzKvT1ph4LcTEGvXrg6GK5kIBavH9FBwQATyIfLaFTKjI8B748XHQX5doE",
"outdoor_night":"ANWiy9QoXK5P6izL4za5q_aBtrvGEJ3iuC0vO1G-5R8orG4Rmx2YXgGGpYSR2cPJ9aKAkwYJzcZlbfZa7eFflUE1viw4FQpsrOenW09tqOJSCROByv882eIwvLEFPhBx0KbmkT09aSSPXA",
"interior_pendant":"ANWiy9QQ2BZs6ZALiG33TXcj0vrEqLGpge6ujBkGTrLtiPRRmwGDm9E-01l2AsdHfyeU5smhqrUBFBEWr6Xx_jOu-Q7vomT44b8s-SqEUMB4uuktmLu8RiInUmmWIECtwKMfiYAS_VjV",
"counter":"ANWiy9SPwpSqzMDfPW3MWcgqMfHfnT8nL-6HwenqrYiakDJRlXKue0jvMMDYgOPXCrtX80fZVGwZEZSR76ozQnO7ex4i5A8tF4c0s84gSxhG5nXcwuW1TqWrWft6GbIL0VHFRwLUlWID",
"window_night":"ANWiy9RVhNnEHVuvfBsvEZ4DfT-1mPCK5tGT0l-8U0U_RMFIDDHv2nV5WP2HBX3yLwSjBHZUIgfxFYsonsoB8_6cLojIcVvCtUPNUYJHpK6tApaF1GoXCm0N2FxHoCQjqy7H0qLp5OGn",
"display_case":"ANWiy9Saw8fiuqtwow8iXQ0BN3VVz-6Gsf3wc_6v8UBpbIJz8xQZqiM-ufcq1dwMbb8y_9ApPUbn5XUuDrJ48kYkvW7mT138WpzvSR_6Dmcbii0mgNEPSmYPnWLHh2pxLp6ZZ08REyvKI45vLg4",
"spaghetti":"ANWiy9QdEDI1dene6Tw8K5gczecsxewFpmJ4J_WaFhsaCGZETT9pjEQI-ZbNdfunMjBAiP_6Uzp9JQ6FCWMZ1Mz0dEfaYaCJzPT-Tj9L3gHaEKPJUx0knjnl_VkxQ_iLze3O7Dt_Mmw3xg",
"pasta_bread":"ANWiy9RkzMPDZgBnC6HQ501WFDZlquWOLM7FCt1tZ8-jRoVSAH7_j8ZHjpvzBolDkS3Eyvd_81HUACUR2YzxxKkhA_iCoPSScM73C6E8_UblN2G2rbufCvbxhBX4AqHxFOplqay3WKJbbjv6K8dy",
"fries":"ANWiy9TXWR9rVLizOAzQawgeMnrORSb1WQBaLAXoZ7EddIVwvjKFKH-bIarg4Lx-FpbERTBTvfaRaogmwO4MgBsR9C_nzzUmVGXrNC5Ik1ghycBLjt9c2Kd6bSt2LiABK4RJdYwYOPKnvQ",
"coffee_black":"ANWiy9R1jbhiIx8--8IwNiz1RZ6zecN2iYiipZRrU5kpdvc9H2AIzJXV7UKVGMiWw7OFK6K71gvWx8K7M-F1MhUANcE9x5y6v9lixJxP7Sv_SS1RGAgVmoBmd-alOLy2rqhMuNeNN6zPL3Cxthw",
}
STOCK = {
"valley":"1723745390402-04eeda8b6444","harvest":"1633281121789-69e58edec7f6","beans_hand":"1633281121982-d94d7d7c5cf0",
"lasagna":"1659561158823-464b9ad7588b","carbonara":"1626300006988-42a927fd80ee","pizza":"1677175183792-e6a9b8b14305",
"pizza2":"1590534247854-e97d5e3feef6","breakfast":"1712746785320-39b26539c1e2","breakfast2":"1655979283362-535e6a167a53",
"iced":"1642647391072-6a2416f048e5","espresso":"1705952285570-113e76f63fb0","sundae":"1624353365286-3f8d62daad51","spanlatte":"1599398054066-846f28917f38","brownie":"1597648152428-f883fbc9c873",
"burger":"1550547660-d9450f859349","sandwich":"1615653633266-1ee0c84500b2","soup":"1613844237701-8f3664fc2eff",
"steak":"1671522636018-485ef1f7cd8f","milkshake":"1553787499-6f9133860278","mojito":"1546171753-97d7676e4602",
"waffle":"1558584724-0e4d32ca55a4","pancakes":"1620991565081-82743a5a499c",
"frenchtoast":"1533089860892-a7c6f0a88666","bruschetta":"1594978583693-8dfdfc93f052",
"paneer":"1567188040759-fb8a883dc6d8","salad":"1614886332795-6ef15400ee2d",
}
def R(k, s=None):
    # Local copies of the cafe's own Google Maps photographs (downloaded, resized to 1800px, recompressed).
    return "img/%s.jpg" % k
def S(k, w=1400):
    return "https://images.unsplash.com/photo-%s?w=%d&q=80&auto=format&fit=crop" % (STOCK[k], w)

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/app.css">
<link rel="canonical" href="{canonical}">
{jsonld}
</head>
<body>

<div class="grain"></div>
<div class="dial" aria-hidden="true"></div>

<nav class="nav">
  <a class="mark" href="index.html">Brew&nbsp;Moon</a>
  <ul>
    <li><a href="index.html#kitchen">Kitchen</a></li>
    <li><a href="menu.html"{menuactive}>Menu</a></li>
    <li><a href="index.html#beans">Beans</a></li>
    <li><a href="index.html#room">The Room</a></li>
    <li><a href="index.html#find">Find Us</a></li>
  </ul>
  <span class="nav__sp" aria-hidden="true"></span>
</nav>
"""

FOOT = """
<footer>
  <div class="wrap fgrid">
    <div>
      <p class="big">Brew Moon</p>
      <p class="muted" style="max-width:30ch;font-size:.92rem">11th Main Road, 8th Cross,<br>NRI Layout, Bengaluru 560016</p>
    </div>
    <div>
      <h4>Hours</h4>
      <ul class="muted">
        <li>Tue — Wed · 9 – 10</li>
        <li>Thu — Sat · 9 – 10:30</li>
        <li>Sunday · 9 – 10</li>
        <li>Monday · Closed</li>
      </ul>
    </div>
    <div>
      <h4>Reach</h4>
      <ul>
        <li><a href="tel:+919886706593">098867 06593</a></li>
        <li><a href="https://maps.app.goo.gl/eADFqPiobjdbHvSBA" target="_blank" rel="noopener">Google Maps</a></li>
        <li><a href="menu.html">Full menu</a></li>
        <li class="muted">Dine-in · Takeaway · Delivery</li>
      </ul>
    </div>
  </div>
  <div class="wrap fbot">
    <span>&copy; <span id="yr">2026</span> The Brew Moon Cafe</span>
    <span>Student project</span>
  </div>
</footer>

<script src="js/app.js"></script>
</body>
</html>
"""

# ---------------------------------------------------------------- INDEX
reel = [
    ("Chicken Lasagna", S("lasagna"), "Most ordered"),
    ("Spaghetti<br>Bolognese", R("spaghetti", "w900-h1200"), ""),
    ("Peri Peri Fries", R("fries", "w900-h1200"), "Popular"),
    ("Peri Peri<br>Chicken Pizza", S("pizza"), "Signature"),
    ("Herbivore's<br>English Breakfast", S("breakfast"), "All day"),
    ("Brownie Sundae", S("sundae", 900), "Till close"),
    ("Greek Frapp&eacute;", S("iced"), ""),
]
reel_html = "\n".join(
    """    <article class="reel__item">
      {tag}<img src="{img}" alt="{alt}" loading="lazy">
      <div class="reel__cap"><h3>{name}</h3></div>
    </article>""".format(
        tag=('<span class="reel__tag">%s</span>' % t) if t else "",
        img=i, alt=n.replace("<br>", " ").replace("&eacute;", "e"), name=n)
    for n, i, t in reel)

reviews = [
    (5, "Had a really pleasant dinner experience here. The caf&eacute; has a very calm, cozy and neatly maintained ambience that makes it perfect to relax and enjoy your meal.", "Muniyaswamy Rajendran", "Local Guide &middot; 7 months ago"),
    (5, "We had a birthday celebration recently here and it was lovely. Staff is very polite and welcoming. Good food too. Ambience is so good and you will get amazing pictures.", "Prakash Reddy", "Local Guide &middot; 6 months ago"),
    (4, "Brew Moon Cafe is a cozy little spot in NRI Layout that&rsquo;s perfect for a relaxed hangout. The cafe offers both indoor and outdoor seating.", "Raj the Gunner", "Local Guide &middot; 8 months ago"),
    (4, "A good place with a very pleasant ambience and tasty food. However, the service definitely needs improvement.", "Reena Kiruba", "1 month ago"),
]
def stars(n):
    return '<span class="rstars" aria-label="%d out of 5 stars">%s%s</span>' % (
        n, "&#9733;" * n, '<i>' + "&#9733;" * (5 - n) + '</i>' if n < 5 else "")
rev_html = "\n".join(
    """      <figure class="rcard r">
        {st}
        <blockquote>{q}</blockquote>
        <figcaption><b>{who}</b><span>{when}</span></figcaption>
      </figure>""".format(st=stars(s), q=q, who=w, when=d)
    for s, q, w, d in reviews)


# ---- structured data (JSON-LD) -------------------------------------------------
import html as _html

SITE = "https://aryan-bot101.github.io/brew-moon-cafe/"

def _t(v):
    """HTML source text -> plain text for JSON."""
    return _html.unescape(v).replace("\u00a0", " ").strip()

def _hours(days, opens, closes):
    return {"@type": "OpeningHoursSpecification", "dayOfWeek": days,
            "opens": opens, "closes": closes}

def biz_ld():
    return {
        "@context": "https://schema.org",
        "@type": "CafeOrCoffeeShop",
        "@id": SITE + "#cafe",
        "name": "The Brew Moon Cafe",
        "url": SITE,
        "image": SITE + "img/exterior_night.jpg",
        "description": "All-day kitchen and coffee bar in NRI Layout, Bengaluru. "
                       "Breakfast served until close, alongside pizza, pasta, grills "
                       "and coffee from Chikmagalur beans.",
        "telephone": "+91-98867-06593",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "7th Main Road, 6th Cross, NRI Layout",
            "addressLocality": "Bengaluru",
            "addressRegion": "Karnataka",
            "postalCode": "560016",
            "addressCountry": "IN",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": 13.0298845, "longitude": 77.678681},
        "openingHoursSpecification": [
            _hours(["Tuesday", "Wednesday"], "09:00", "22:00"),
            _hours(["Thursday", "Friday", "Saturday", "Sunday"], "09:00", "22:30"),
            _hours(["Monday"], "00:00", "00:00"),
        ],
        "servesCuisine": ["Continental", "Italian", "Breakfast", "Coffee"],
        "priceRange": "\u20b9\u20b9",
        "currenciesAccepted": "INR",
        "acceptsReservations": False,
        "hasMenu": {"@id": SITE + "menu.html#menu"},
        "sameAs": ["https://maps.app.goo.gl/eADFqPiobjdbHvSBA"],
    }

def menu_ld():
    sections = []
    for name, note, items in MENU:
        sections.append({
            "@type": "MenuSection",
            "name": _t(name),
            "description": _t(note),
            "hasMenuItem": [
                {k: v for k, v in (
                    ("@type", "MenuItem"),
                    ("name", _t(n)),
                    ("description", _t(d) or None),
                    ("offers", {"@type": "Offer", "price": pr,
                                "priceCurrency": "INR"}),
                ) if v is not None}
                for n, d, pr, _img in items
            ],
        })
    return {
        "@context": "https://schema.org",
        "@type": "Menu",
        "@id": SITE + "menu.html#menu",
        "name": "The Brew Moon Cafe menu",
        "inLanguage": "en",
        "hasMenuSection": sections,
    }

def ld(obj):
    return ('<script type="application/ld+json">\n'
            + json.dumps(obj, indent=2, ensure_ascii=False)
            + "\n</script>")

index = HEAD.format(
    canonical=SITE,
    jsonld=ld(biz_ld()),
    title="The Brew Moon Cafe &mdash; NRI Layout, Bengaluru",
    desc="All-day kitchen and coffee bar in NRI Layout, Bengaluru. Breakfast until close, pasta, pizza and coffee roasted from Chikmagalur beans. Open till 10.",
    menuactive="") + """
<!-- ============ HERO ============ -->
<header class="hero" id="top">
  <div class="hero__img">
    <img src="{hero}" alt="The Brew Moon Cafe at night, lit from inside" fetchpriority="high">
  </div>
  <div class="hero__inner wrap">
    <div class="hero__row">
      <div>
        <p class="kicker">Pull up a chair.</p>
        <h1 class="display">Brew<br><em>Moon</em></h1>
      </div>
      <div class="hero__meta">
        <span class="status" id="status"><span class="dot"></span><span class="txt">Open now</span></span>
        <p class="muted" style="margin:0;max-width:26ch;font-size:.95rem">
          All-day kitchen &amp; coffee bar.<br>NRI Layout, Bengaluru.
        </p>
      </div>
    </div>
  </div>
  <div class="hero__scroll">Scroll</div>
</header>

<!-- ============ MARQUEE ============ -->
<div class="marquee" aria-hidden="true">
  <div class="marquee__track">
    <span>Lasagna <i>&#10038;</i></span><span>Aglio e Olio <i>&#10038;</i></span><span>Peri Peri <i>&#10038;</i></span>
    <span>Greek Frapp&eacute; <i>&#10038;</i></span><span>Brownie Sundae <i>&#10038;</i></span><span>Full English <i>&#10038;</i></span>
    <span>Stroganoff <i>&#10038;</i></span><span>Cold Coffee <i>&#10038;</i></span>
    <span>Lasagna <i>&#10038;</i></span><span>Aglio e Olio <i>&#10038;</i></span><span>Peri Peri <i>&#10038;</i></span>
    <span>Greek Frapp&eacute; <i>&#10038;</i></span><span>Brownie Sundae <i>&#10038;</i></span><span>Full English <i>&#10038;</i></span>
    <span>Stroganoff <i>&#10038;</i></span><span>Cold Coffee <i>&#10038;</i></span>
  </div>
</div>

<!-- ============ KITCHEN ============ -->
<section class="pad" id="kitchen">
  <div class="wrap split">
    <div class="r">
      <p class="kicker">The kitchen</p>
      <h2 class="display" style="margin:.3em 0">Breakfast<br>doesn't<br>end at 11.</h2>
      <p class="lead">Eggs at nine. Lasagna at nine. The oven stays on until the last table leaves.</p>
      <div class="rule"></div>
      <p class="muted" style="font-size:.9rem;letter-spacing:.06em">Breakfast &middot; Pasta &middot; Pizza &middot; Grills &middot; Coffee</p>
    </div>
    <div class="frame frame--tall r d1">
      <img src="{counter}" alt="The bakes and dessert counter at The Brew Moon Cafe" loading="lazy">
    </div>
  </div>
</section>

<!-- ============ REEL (no prices) ============ -->
<section id="reel" style="padding-bottom:clamp(60px,9vh,110px)">
  <div class="wrap reel-head r">
    <h2 class="display">The usual suspects</h2>
    <div class="reel-actions">
      <a class="cta cta--sm" href="menu.html">See the full menu</a>
      <span class="reel-hint">Drag &rarr;</span>
    </div>
  </div>

  <div class="reel">
{reel}
  </div>
</section>

<!-- ============ BAND ============ -->
<div class="band">
  <div class="wrap">
    <div class="r"><b>4.3</b><span>442 Google reviews</span></div>
    <div class="r d1"><b>9&mdash;10</b><span>Daily, Tue to Sun</span></div>
    <div class="r d2"><b>In &amp; Out</b><span>Indoor and open-air seating</span></div>
    <div class="r d3"><b>Free</b><span>Street parking</span></div>
  </div>
</div>

<!-- ============ BEANS (valley background) ============ -->
<section class="beans" id="beans">
  <div class="beans__bg">
    <img src="{valley}" alt="Coffee-growing valley in the Chikmagalur hills" loading="lazy">
  </div>
  <div class="wrap beans__in">
    <p class="kicker r">The beans</p>
    <h2 class="display r d1" style="margin:.2em 0 .4em">Four hours<br>west of here.</h2>
    <p class="lead r d2" style="color:#E8E2D8">Arabica grown at 1,100 metres in the Chikmagalur hills, under shade, on estates small enough that the picking is still done by hand.</p>

    <ol class="journey">
      <li class="r"><span>01</span><h3>Picked ripe</h3><p>Only the red cherries, hand-sorted on the slope the morning they come off the tree.</p></li>
      <li class="r d1"><span>02</span><h3>Washed &amp; dried</h3><p>Pulped at the estate, fermented overnight, then sun-dried on raised beds for a cleaner cup.</p></li>
      <li class="r d2"><span>03</span><h3>Roasted small</h3><p>Ten-kilo lots, medium-dark, so the chocolate comes forward without burning off the fruit.</p></li>
      <li class="r d3"><span>04</span><h3>Pulled here</h3><p>On our bar within a fortnight of the roast date. Never older. That is the whole secret.</p></li>
    </ol>
  </div>
</section>

<!-- ============ REVIEWS ============ -->
<section class="pad" style="background:var(--ink-2)" id="reviews">
  <div class="wrap">
    <div class="reviews-head r">
      <div>
        <p class="kicker">What people say</p>
        <h2 class="display">4.3 out of 5</h2>
      </div>
      <p class="muted" style="margin:0;font-size:.9rem">Across 442 Google reviews &middot;
        <a href="https://maps.app.goo.gl/eADFqPiobjdbHvSBA" target="_blank" rel="noopener">read them all</a></p>
    </div>
    <div class="reviews">
{reviews}
    </div>
  </div>
</section>

<!-- ============ THE ROOM (real photos) ============ -->
<section class="pad" id="room">
  <div class="wrap">
    <div class="split" style="align-items:end">
      <div class="r">
        <p class="kicker">The room</p>
        <h2 class="display" style="margin:.3em 0">Quiet enough<br>to work.<br>Warm enough<br>to stay.</h2>
        <p class="lead">Laptops welcome till four. Birthdays welcome after.</p>
      </div>
      <div class="frame frame--tall r d1">
        <img src="{room1}" alt="Warm interior of The Brew Moon Cafe" loading="lazy">
      </div>
    </div>

    <div class="room-grid">
      <div class="frame r"><img src="{room2}" alt="Open-air seating at night" loading="lazy"></div>
      <div class="frame r d1"><img src="{room3}" alt="Pendant lighting over the tables" loading="lazy"></div>
      <div class="frame r d2"><img src="{room4}" alt="Window seating after dark" loading="lazy"></div>
      <div class="frame r d3"><img src="{room5}" alt="The self-service counter" loading="lazy"></div>
    </div>
  </div>
</section>

<!-- ============ CLOSER ============ -->
<section class="closer" id="find">
  <div class="closer__img">
    <img src="{closer}" alt="The Brew Moon Cafe lit up after dark" loading="lazy">
  </div>
  <div class="closer__in">
    <p class="kicker r">11th Main, 8th Cross &middot; NRI Layout</p>
    <h2 class="display r d1" style="margin:.25em 0">Tonight?</h2>
    <div class="r d2">
      <a class="cta cta--solid" href="tel:+919886706593">Call 098867 06593</a>
      <a class="cta" href="https://maps.app.goo.gl/eADFqPiobjdbHvSBA" target="_blank" rel="noopener">Directions</a>
    </div>
  </div>
</section>
""".format(
    hero=R("exterior_night", "w2000-h1500"),
    counter=R("display_case", "w900-h1200"),
    reel=reel_html,
    valley=S("valley", 2000),
    reviews=rev_html,
    room1=R("interior_warm", "w900-h1200"),
    room2=R("outdoor_night"),
    room3=R("interior_pendant"),
    room4=R("window_night"),
    room5=R("counter"),
    closer=R("interior_pendant", "w2000-h1500"),
) + FOOT

open(OUT + "index.html", "w").write(index)

# ---------------------------------------------------------------- MENU
MENU = [
 ("All Day Breakfast", "Served from nine until the kitchen closes.", [
   ("Classic English Breakfast", "Bacon, sausage, fried egg, mushroom, baked beans, grilled tomato, hash brown &amp; toast", "390", S("breakfast")),
   ("Herbivore's English Breakfast", "Mushroom, egg or cottage cheese, baked beans, grilled tomato, mashed potato, hash brown &amp; toast", "390", S("breakfast2")),
   ("American Breakfast", "Two pancakes, bacon or chicken ham, sausages, fried egg, beans, mushroom, hash brown", "410", S("pancakes")),
   ("Nutella French Toast", "Served with scrambled eggs", "300", S("frenchtoast")),
   ("Chocolate Waffle", "Vanilla ice cream &amp; chocolate syrup", "270", S("waffle")),
   ("Keto Breakfast", "Mushrooms, paneer, sausages, scrambled eggs, bacon or chicken ham, saut&eacute;ed veg", "390", S("breakfast")),
 ]),
 ("Pizza", "Twelve inches, thin base, baked to order.", [
   ("Margherita Pizza", "", "270", S("pizza2")),
   ("Peri Peri Chicken Pizza", "", "360", S("pizza")),
   ("Garden Fresh Pizza", "", "330", S("pizza2")),
   ("Chicken Pepperoni Pizza", "", "320", S("pizza")),
   ("Meat Lover's Pizza", "", "390", S("pizza")),
   ("Lamb Bolognese Pizza", "", "410", S("pizza2")),
 ]),
 ("Pasta", "Spaghetti, penne or rigatoni. Veg, chicken or seafood.", [
   ("Pasta Bolognese", "", "340", R("spaghetti", "w900-h700")),
   ("Carbonara with Bacon", "", "370", S("carbonara")),
   ("Chicken Aglio e Olio", "Spaghetti tossed in olive oil &amp; spices", "340", R("pasta_bread", "w900-h700")),
   ("Chicken Penne Alfredo", "", "360", S("carbonara")),
   ("Mac n Cheese &mdash; Veg", "", "280", S("carbonara")),
   ("Seafood Penne Alfredo", "", "380", R("pasta_bread", "w900-h700")),
 ]),
 ("Main Course", "Plated with saut&eacute;ed vegetables and mashed potato or rice.", [
   ("Lasagna &mdash; Chicken", "", "360", S("lasagna")),
   ("Lasagna &mdash; Veg", "", "330", S("lasagna")),
   ("Chicken Stroganoff", "Buttery mushroom cream, white wine, herbed rice", "380", S("steak")),
   ("Chicken Florentine", "Cashew, spinach, paneer, brown sauce", "370", S("steak")),
   ("Peri Peri Cottage Cheese Steak", "Creamy buttery peri peri sauce", "350", S("steak")),
   ("Lamb Steak", "Mushroom pepper sauce", "430", S("steak")),
 ]),
 ("Appetisers", "For the table.", [
   ("Peri Peri Fries", "", "160", R("fries", "w900-h700")),
   ("Peri Peri Cheesy Fries", "", "250", R("fries", "w900-h700")),
   ("Cheesy Garlic Bread", "", "260", R("pasta_bread", "w900-h700")),
   ("Tomato Basil Bruschetta", "", "250", S("bruschetta")),
   ("Chilli Garlic Paneer", "", "310", S("paneer")),
   ("Veg Nuggets", "", "160", S("paneer")),
 ]),
 ("Soups &amp; Salads", "", [
   ("Cream of Broccoli Soup", "", "280", S("soup")),
   ("Creamy Chicken Soup", "", "280", S("soup")),
   ("Cream of Mushroom Soup", "", "270", S("soup")),
   ("Clear Veg Soup", "", "260", S("soup")),
 ]),
 ("Burgers &amp; Sandwiches", "", [
   ("Classic Chicken Burger", "", "280", S("burger")),
   ("Veg Burger", "", "240", S("burger")),
   ("Club Sandwich", "", "260", S("sandwich")),
   ("Grilled Cheese Sandwich", "", "220", S("sandwich")),
 ]),
 ("Coffee &amp; Cold", "Chikmagalur arabica, roasted in small lots.", [
   ("Greek Frapp&eacute;", "Whisked coffee, ice, milk", "200", S("iced")),
   ("Spanish Latte", "Condensed milk &amp; honey", "200", S("spanlatte", 900)),
   ("Cold Coffee", "", "200", S("iced")),
   ("Iced Americano", "", "170", R("coffee_black", "w900-h700")),
   ("Salted Caramel Latte", "", "200", S("espresso")),
   ("Chocolate Milk Shake", "", "210", S("milkshake")),
   ("Virgin Mojito", "", "140", S("mojito")),
   ("Litchi Lemonade", "", "180", S("mojito")),
 ]),
 ("Dessert", "", [
   ("Brownie Sundae", "", "210", S("sundae", 900)),
   ("Plain Brownie", "", "120", S("brownie")),
   ("Classic Waffle", "Vanilla ice cream &amp; maple syrup", "270", S("waffle")),
 ]),
]

def section(name, note, items):
    cards = "\n".join(
      """      <article class="mcard r">
        <div class="mcard__img"><img src="{img}" alt="{alt}" loading="lazy"></div>
        <div class="mcard__body">
          <h3>{n}</h3>
          {d}
          <p class="mcard__price">&#8377;{p}</p>
        </div>
      </article>""".format(img=i, alt=n.replace("&mdash;", "-").replace("&eacute;", "e"),
                           n=n, d=('<p class="mcard__desc">%s</p>' % d) if d else "", p=p)
      for n, d, p, i in items)
    return """  <section class="msec">
    <div class="wrap msec__head r">
      <h2 class="display">{name}</h2>
      {note}
    </div>
    <div class="wrap mgrid">
{cards}
    </div>
  </section>""".format(name=name, note=('<p class="muted">%s</p>' % note) if note else "", cards=cards)

menu = HEAD.format(
    canonical=SITE + "menu.html",
    jsonld=ld(menu_ld()),
    title="Menu &mdash; The Brew Moon Cafe",
    desc="The full menu at The Brew Moon Cafe, NRI Layout, Bengaluru: all-day breakfast, pizza, pasta, mains, burgers, coffee and dessert, with prices.",
    menuactive=' class="is-active"') + """
<header class="mhead">
  <div class="wrap">
    <p class="kicker r">The full list</p>
    <h1 class="display r d1">Menu</h1>
    <p class="lead r d2">Everything we make, all day, every day but Monday.</p>
    <div class="r d3" style="margin-top:1.6rem">
      <a class="cta cta--solid" href="tel:+919886706593">Call to order</a>
      <a class="cta" href="index.html">Back home</a>
    </div>
  </div>
</header>

<div class="mjumpbar">
<nav class="mjump wrap" aria-label="Menu sections">
""" + "\n".join('  <a href="#s%d">%s</a>' % (i, n) for i, (n, _, _) in enumerate(MENU)) + """
</nav>
</div>

<main>
""" + "\n".join(section(n, note, items).replace('<section class="msec">', '<section class="msec" id="s%d">' % i)
                for i, (n, note, items) in enumerate(MENU)) + """
  <p class="wrap muted" style="font-size:.8rem;letter-spacing:.06em;padding-block:10px 60px">
    Prices in rupees, taxes as applicable. Menu subject to change.
  </p>
</main>
""" + FOOT

open(OUT + "menu.html", "w").write(menu)
print("index.html %d bytes, menu.html %d bytes" % (len(index), len(menu)))
