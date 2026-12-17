"""
Builds the Meenakshi Medicals website (six HTML pages next to this file).

To put in the real business details: edit DETAILS below, then run
    python build.py
The values below are SAMPLE / MOCK data only.
"""
import pathlib
import re

OUT = pathlib.Path(__file__).parent

DETAILS = {
    "LEGAL_ENTITY": "Meenakshi Medicals (Proprietor: V. Srinivasa Rao)",
    "ADDRESS": "D.No. 2-24, Main Road, Suryaraopeta",
    "CITY": "Kakinada",
    "STATE": "Andhra Pradesh",
    "PINCODE": "533001",
    "PHONE": "+91 98765 43210",
    "EMAIL": "care@meenakshimedicals.in",
    "DRUG_LICENCE_NO": "AP/KKD/20B/0000 & AP/KKD/21B/0000",
    "GSTIN": "37ABCDE1234F1Z5",
    "STORE_HOURS": "Mon–Sat 8:00 AM – 10:00 PM, Sun 9:00 AM – 1:00 PM",
    "GRIEVANCE_OFFICER": "V. Srinivasa Rao",
    "DELIVERY_AREA": "Kakinada city and nearby areas (pincodes 533001 – 533008), and across Andhra Pradesh by courier",
    "LOCAL_DELIVERY_TIME": "Same day for orders confirmed before 6:00 PM; orders confirmed later are delivered the next morning",
    "COURIER_DELIVERY_TIME": "2 – 5 working days",
    "DELIVERY_CHARGES": "We do not charge for delivery: home delivery is free on every order",
    "MIN_EXPIRY_MONTHS": "3",
    "RX_REJECTION_CHARGE": "2%",
    "LAB_PARTNER": "a certified partner diagnostic laboratory",
    "LAB_REPORT_TIME": "24 – 48 hours for most tests",
    # The FastMeds ordering app (web version until the Play Store listing is live)
    "APP_URL": "https://pharma-customer.onrender.com",
}


def fill(text):
    """Put DETAILS into the [[NAME]] slots; phone links get the number without spaces."""
    text = text.replace('href="tel:[[PHONE]]"', 'href="tel:' + DETAILS["PHONE"].replace(" ", "") + '"')
    return re.sub(r"\[\[([A-Z_]+)\]\]", lambda m: DETAILS[m.group(1)], text)


UPDATED = "16 December 2026"

# Small line icons (stroke uses currentColor)
def icon(name):
    paths = {
        "cross": '<path d="M12 5v14M5 12h14"/>',
        "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/>',
        "user-check": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-3.9 3.1-7 7-7s7 3.1 7 7"/><path d="M16 11l2 2 4-4"/>',
        "truck": '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
        "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
        "check": '<path d="M5 12l5 5 9-10"/>',
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0114 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
        "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 001 1h14a1 1 0 001-1v-3"/>',
        "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
        "box": '<path d="M21 8l-9-5-9 5 9 5 9-5zM3 8v8l9 5 9-5V8M12 13v8"/>',
        "flask": '<path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 001.3 2h13.4a1.5 1.5 0 001.3-2L14 9V3"/><path d="M7 15h10"/>',
        "file": '<path d="M14 3H6a1 1 0 00-1 1v16a1 1 0 001 1h12a1 1 0 001-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
        "bell": '<path d="M6 8a6 6 0 0112 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 004 0"/>',
        "gift": '<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v8h14v-8M12 8v13M12 8S10 3 7.5 4.5 9 8 12 8zM12 8s2-5 4.5-3.5S15 8 12 8z"/>',
        "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
        "smartphone": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "play": '<path d="M6 3.5v17a1 1 0 001.5.9l14-8.5a1 1 0 000-1.8l-14-8.5A1 1 0 006 3.5z"/>',
    }
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>')


LOGO = ('<span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" '
        'stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></span>')

NAV = [("index.html", "Home"), ("index.html#app", "FastMeds app"), ("index.html#services", "Medicines"), ("index.html#lab-tests", "Lab tests"),
       ("index.html#how", "How it works"), ("index.html#faq", "FAQ"), ("contact.html", "Contact")]


def header(active):
    links = "".join(f'<a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="topbar"><div class="wrap">
  <span>Order on the <a href="[[APP_URL]]" target="_blank" rel="noopener">FastMeds app</a> · Free same-day delivery in [[CITY]]</span>
  <span class="hide-sm">Call <a href="tel:[[PHONE]]">[[PHONE]]</a> · [[STORE_HOURS]]</span>
</div></div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Meenakshi Medicals home">
      {LOGO}
      <span class="brand-name">Meenakshi Medicals<small>Pharmacy &amp; lab tests · [[CITY]]</small></span>
    </a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle">
    <label for="nav-toggle" class="nav-btn" aria-label="Open menu"><span></span></label>
    <nav class="nav" aria-label="Main">{links}<a class="btn btn-primary btn-sm nav-cta" href="tel:[[PHONE]]">{icon("phone")} Call to order</a></nav>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html">{LOGO}<span class="brand-name">Meenakshi Medicals<small>Licensed pharmacy · [[CITY]]</small></span></a>
        <p class="about">Genuine medicines with same-day delivery, and lab tests with home sample collection, from your trusted neighbourhood pharmacy.</p>
      </div>
      <div>
        <h4>Visit us</h4>
        <p>[[LEGAL_ENTITY]]<br>[[ADDRESS]]<br>[[CITY]], [[STATE]] – [[PINCODE]]</p>
        <p style="margin-top:10px">Drug Licence: [[DRUG_LICENCE_NO]]<br>GSTIN: [[GSTIN]]</p>
      </div>
      <div>
        <h4>Policies</h4>
        <ul>
          <li><a href="privacy-policy.html">Privacy Policy</a></li>
          <li><a href="terms.html">Terms &amp; Conditions</a></li>
          <li><a href="refund-policy.html">Cancellation &amp; Refunds</a></li>
          <li><a href="shipping-policy.html">Shipping &amp; Delivery</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:[[PHONE]]">[[PHONE]]</a></li>
          <li><a href="mailto:[[EMAIL]]">[[EMAIL]]</a></li>
          <li>[[STORE_HOURS]]</li>
          <li><a href="contact.html">Contact us →</a></li>
          <li><a href="[[APP_URL]]" target="_blank" rel="noopener">Order on FastMeds →</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 Meenakshi Medicals. All rights reserved.</span>
      <span>Prices in Indian Rupees (₹), MRP inclusive of GST.</span>
    </div>
  </div>
</footer>
<a class="fab" href="tel:[[PHONE]]" aria-label="Call Meenakshi Medicals">{icon("phone")}</a>'''


def page(filename, title, description, active, body):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#0b7a5a">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
{header(active)}
<main>
{body}
</main>
{FOOTER}
</body>
</html>
'''
    (OUT / filename).write_text(fill(html), encoding="utf-8")


POLICY_LINKS = [("privacy-policy.html", "Privacy"), ("terms.html", "Terms"),
                ("refund-policy.html", "Cancellation & Refunds"), ("shipping-policy.html", "Shipping & Delivery")]


def policy(filename, title, intro, body):
    others = "".join(f'<a href="{h}"{" class=\"active\"" if h == filename else ""}>{t}</a>' for h, t in POLICY_LINKS)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    page(filename, f"{title} | Meenakshi Medicals", f"{title} of Meenakshi Medicals: {intro}", filename, f'''
<div class="page-head"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Policies</div>
  <h1>{title}</h1>
  <p>Last updated: {UPDATED}</p>
  <div class="policy-nav">{others}</div>
</div></div>
<div class="policy"><div class="wrap"><div class="policy-body">
{body}
</div></div></div>''')


def cat(img, title, text, tag, amber=False):
    return f'''<article class="cat">
        <div class="cat-img"><img src="img/{img}" alt="{title}" loading="lazy" width="900" height="600"></div>
        <div class="cat-body"><h3>{title}</h3><p>{text}</p><span class="tag{" amber" if amber else ""}">{tag}</span></div>
      </article>'''


def feature(ic, title, text):
    return f'<div class="feature"><div class="ico">{icon(ic)}</div><div><h3>{title}</h3><p>{text}</p></div></div>'


def step(ic, title, text):
    return f'<div class="step"><div class="ico">{icon(ic)}</div><h3>{title}</h3><p>{text}</p></div>'


def check(title, text):
    return f'<li><span class="ck">{icon("check")}</span><div><strong>{title}</strong><span>{text}</span></div></li>'


FAQS = [
    ("What is the FastMeds app?", "FastMeds is the ordering app for Meenakshi Medicals. Use it to order medicines, upload prescriptions, book lab tests, track your rider live and download reports. <a href=\"[[APP_URL]]\" target=\"_blank\" rel=\"noopener\">Open FastMeds in your browser</a>. The Android app is coming soon to Google Play."),
    ("Do you deliver the same day?", "Yes. Orders confirmed before 6:00 PM are delivered the same day within [[CITY]], free of charge. Orders confirmed later arrive the next morning."),
    ("How do I order prescription medicines?", "Add the medicines to your cart, upload a clear photo of a valid prescription and pay. Our registered pharmacist checks the prescription before your order is packed."),
    ("What if my prescription is not accepted?", "We cancel the order and refund what you paid, less [[RX_REJECTION_CHARGE]] transaction charges. You see this at checkout before you pay."),
    ("Can I cancel my order?", "Yes, in the app while the order is waiting for confirmation, for a full refund. After that, call us and we will cancel it if it has not been dispatched."),
    ("How do lab tests work?", "Book a test, choose home sample collection or a visit to our centre, and pick a slot. Pay at collection. The report appears in the app, usually within [[LAB_REPORT_TIME]]."),
    ("Which payment methods do you accept?", "UPI, debit and credit cards, net banking and wallets through a secure payment gateway, or pay on delivery by cash or UPI."),
]

def app_feat(ic, title, text):
    return f'<li><span class="af-ico">{icon(ic)}</span><div><strong>{title}</strong><span>{text}</span></div></li>'


# Phone mockup of the FastMeds home screen (HTML, so it stays sharp and needs no screenshot)
PHONE = f'''<div class="phone" aria-hidden="true">
        <div class="phone-screen">
          <div class="ph-status"><span>9:41</span><span class="ph-notch"></span><span>5G ▮▮▮</span></div>
          <div class="ph-head">
            <img src="img/fastmeds-logo.png" alt="" width="34" height="34">
            <div><b>Fast<em>Meds</em></b><small>Deliver to [[CITY]] [[PINCODE]]</small></div>
            <span class="ph-bell">{icon("bell")}</span>
          </div>
          <div class="ph-search">{icon("search")} Search medicines, lab tests…</div>
          <div class="ph-banner">
            <div><b>Upload prescription</b><small>Pharmacist checks it in minutes</small></div>
            <span>{icon("upload")}</span>
          </div>
          <div class="ph-cats">
            <div><span>{icon("cross")}</span>Medicines</div>
            <div><span>{icon("flask")}</span>Lab tests</div>
            <div><span>{icon("shield")}</span>Wellness</div>
            <div><span>{icon("calendar")}</span>Refills</div>
          </div>
          <div class="ph-track">
            <div class="ph-track-top"><b>Order #FM2417</b><span>Out for delivery</span></div>
            <div class="ph-bar"><i></i></div>
            <small>{icon("truck")} Arriving today by 7:30 PM · Track live</small>
          </div>
          <div class="ph-tabs"><span class="on">{icon("box")}</span><span>{icon("search")}</span><span>{icon("file")}</span><span>{icon("user-check")}</span></div>
        </div>
      </div>'''

APP_SECTION = f'''<section id="app" class="app-promo">
  <div class="wrap split">
    <div>
      <span class="app-tag"><img src="img/fastmeds-logo.png" alt="" width="24" height="24"> FastMeds · by Meenakshi Medicals</span>
      <h2>Order faster with the <em>FastMeds</em> app</h2>
      <p class="app-lead">Everything you get at our counter, on your phone. Order medicines, upload prescriptions, book lab tests and watch your rider arrive, all in one app.</p>
      <ul class="app-feats">
        {app_feat("upload", "Upload prescriptions", "Snap a photo. Our pharmacist checks it.")}
        {app_feat("map", "Live rider tracking", "See your order on the map.")}
        {app_feat("flask", "Book lab tests", "Home sample collection.")}
        {app_feat("file", "Reports &amp; invoices", "Saved in the app, always.")}
        {app_feat("bell", "Refill reminders", "Never run out of regular medicines.")}
        {app_feat("gift", "Rewards", "Earn points on every order.")}
      </ul>
      <div class="app-btns">
        <a class="btn btn-white" href="[[APP_URL]]" target="_blank" rel="noopener">{icon("smartphone")} Open FastMeds {icon("arrow")}</a>
        <span class="store-soon">{icon("play")}<span><small>Coming soon on</small>Google Play</span></span>
      </div>
      <p class="app-note">Works in any phone or computer browser today. No download needed.</p>
    </div>
    <div class="app-visual">
      {PHONE}
      <div class="float-card app-fc"><span class="dot" style="background:#e7f5ef;color:#0b7a5a">{icon("user-check")}</span><div>Prescription verified<small>2 min ago</small></div></div>
    </div>
  </div>
</section>'''

HOME = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <span class="pill"><b>Licensed</b> Drug Licence [[DRUG_LICENCE_NO]]</span>
      <h1>Genuine medicines, <em>delivered today</em>.</h1>
      <p class="lead">Order prescription medicines and health essentials from Meenakshi Medicals, and book lab tests with sample collection at home.
      Every prescription is checked by our registered pharmacist.</p>
      <div class="btns">
        <a class="btn btn-primary" href="[[APP_URL]]" target="_blank" rel="noopener">{icon("smartphone")} Order on FastMeds</a>
        <a class="btn btn-light" href="#lab-tests">{icon("flask")} Book a lab test</a>
      </div>
      <div class="hero-stats">
        <div><strong>Same day</strong><span>delivery</span></div>
        <div><strong>₹0</strong><span>delivery fee</span></div>
        <div><strong>100%</strong><span>genuine stock</span></div>
      </div>
    </div>
    <div class="hero-visual">
      <div class="hero-img"><img src="img/hero-pharmacy.jpg" alt="Medicines arranged in the shape of a heart" width="1200" height="800"></div>
      <div class="float-card fc-2"><span class="dot" style="background:#e7f5ef;color:#0b7a5a">{icon("user-check")}</span><div>Prescription verified<small>by our pharmacist</small></div></div>
      <div class="float-card fc-1"><span class="dot" style="background:#fff6e5;color:#b7791f">{icon("truck")}</span><div>Out for delivery<small>arriving today</small></div></div>
    </div>
  </div>
</section>

<div class="features"><div class="wrap"><div class="grid">
  {feature("shield", "Genuine medicines", "From authorised distributors")}
  {feature("user-check", "Pharmacist verified", "Every prescription checked")}
  {feature("truck", "Same-day delivery", "Free, on every order")}
  {feature("lock", "Secure payments", "UPI, cards, net banking")}
</div></div></div>

{APP_SECTION}

<section id="services">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">What we offer</span>
      <h2>Everything your family needs for good health</h2>
      <p>Prices are shown as MRP in Indian Rupees (₹), inclusive of GST. You see the final amount before you confirm.</p>
    </div>
    <div class="cards">
      {cat("cat-prescription.jpg", "Prescription medicines", "Upload your doctor's prescription. Our pharmacist verifies it and prepares your order.", "Valid prescription needed", True)}
      {cat("cat-otc.jpg", "Everyday care", "Pain relief, cold and cough, digestive care, first aid and daily essentials.", "No prescription needed")}
      {cat("cat-chronic.jpg", "Chronic care refills", "Regular medicines for diabetes, blood pressure, thyroid and more, with refill reminders.", "Refill reminders")}
      {cat("cat-wellness.jpg", "Wellness &amp; nutrition", "Vitamins, supplements, ayurvedic and nutrition products from trusted brands.", "Trusted brands")}
      {cat("cat-devices.jpg", "Health devices", "BP monitors, glucometers and strips, thermometers, nebulisers and supports.", "Home monitoring")}
      {cat("cat-personal.jpg", "Personal &amp; baby care", "Baby care, skin care, hygiene and personal care products for the whole family.", "For the whole family")}
    </div>
  </div>
</section>

<section id="lab-tests" class="tint">
  <div class="wrap split">
    <div class="media">
      <img src="img/lab.jpg" alt="Samples being tested in a diagnostic laboratory" loading="lazy" width="900" height="600">
      <div class="media-badge"><span class="dot">{icon("file")}</span><div>Reports in the app<small>usually within [[LAB_REPORT_TIME]]</small></div></div>
    </div>
    <div>
      <span class="kicker">Lab tests</span>
      <h2 style="font-size:clamp(26px,4.4vw,40px);font-weight:800;margin-bottom:12px">Lab tests, with sample collection at home</h2>
      <p style="color:var(--muted);font-size:17px">Each test shows its price (₹), sample type, preparation and report time before you book. Tests are processed by [[LAB_PARTNER]].</p>
      <ul class="checks">
        {check("Choose a test and a slot", "Pick a test or package, the patient's details and a convenient time.")}
        {check("Home collection or walk-in", "A trained phlebotomist visits you, or you visit our centre.")}
        {check("Pay at collection", "No advance needed. Cancel free any time before the sample is collected.")}
      </ul>
      <div class="chips">
        <span class="chip">Complete blood count</span><span class="chip">Blood sugar &amp; HbA1c</span><span class="chip">Lipid profile</span>
        <span class="chip">Thyroid</span><span class="chip">Liver &amp; kidney</span><span class="chip">Vitamin D &amp; B12</span><span class="chip">Full body check-up</span>
      </div>
      <a class="btn btn-primary" href="tel:[[PHONE]]">{icon("calendar")} Book a test</a>
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">How it works</span>
      <h2>From the FastMeds app to your doorstep, the same day</h2>
      <p>Simple, safe and transparent at every step.</p>
    </div>
    <div class="steps">
      {step("search", "Choose products", "Open the <a href='[[APP_URL]]' target='_blank' rel='noopener'>FastMeds app</a>, find your medicines and add them to your cart.")}
      {step("upload", "Upload prescription", "For prescription medicines, upload a clear photo of a valid prescription.")}
      {step("card", "Pay securely", "Pay online by UPI, card, net banking or wallet, or pay on delivery.")}
      {step("box", "We check and pack", "Our pharmacist verifies the order; batch and expiry are checked on every item.")}
      {step("truck", "Delivered today", "Orders confirmed before 6 PM arrive the same day, free. Track them live.")}
    </div>
  </div>
</section>

<section id="about" class="tint">
  <div class="wrap split rev">
    <div class="media">
      <img src="img/about-medicines.jpg" alt="Medicine strips" loading="lazy" width="900" height="600">
      <div class="media-badge"><span class="dot">{icon("shield")}</span><div>Licensed retail pharmacy<small>[[CITY]], [[STATE]]</small></div></div>
    </div>
    <div>
      <span class="kicker">About us</span>
      <h2 style="font-size:clamp(26px,4.4vw,40px);font-weight:800;margin-bottom:12px">Your trusted neighbourhood pharmacy</h2>
      <p style="color:var(--muted);font-size:17px">Meenakshi Medicals is a licensed retail pharmacy in [[CITY]], operated by [[LEGAL_ENTITY]].
      We serve our community at our store and online, so families get the medicines they need without the wait.</p>
      <ul class="checks">
        {check("Prescription medicines only on a valid prescription", "As required by the Drugs and Cosmetics Act, 1940. No narcotic or psychotropic medicines are sold online.")}
        {check("Cold-chain care", "Insulin and other refrigerated medicines are packed with ice packs and delivered quickly.")}
        {check("A GST invoice with every order", "Clear pricing at MRP, inclusive of GST.")}
      </ul>
      <div class="licence">
        <div><span>Drug Licence No.</span><strong>[[DRUG_LICENCE_NO]]</strong></div>
        <div><span>GSTIN</span><strong>[[GSTIN]]</strong></div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="band">
      <div style="position:relative;z-index:1">
        <h2>Safe, secure payments</h2>
        <p>Online payments are processed by a PCI-DSS compliant payment gateway. We never see or store your full card details.
        If a prescription is not accepted, you are refunded less [[RX_REJECTION_CHARGE]] transaction charges, as explained at checkout.</p>
      </div>
      <div class="chips">
        <span class="chip">UPI</span><span class="chip">Debit cards</span><span class="chip">Credit cards</span>
        <span class="chip">Net banking</span><span class="chip">Wallets</span><span class="chip">Pay on delivery</span>
      </div>
    </div>
  </div>
</section>

<section id="faq" class="tint">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">FAQ</span>
      <h2>Questions, answered</h2>
    </div>
    <div class="faq">
      {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)}
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Contact</span>
      <h2>Visit or reach us</h2>
      <p>Questions about an order, a prescription or a lab test? We're happy to help.</p>
    </div>
    <div class="contact-grid">
      <div class="contact-card"><div class="ico">{icon("phone")}</div><h3>Call us</h3><a href="tel:[[PHONE]]">[[PHONE]]</a></div>
      <div class="contact-card"><div class="ico">{icon("mail")}</div><h3>Email</h3><a href="mailto:[[EMAIL]]">[[EMAIL]]</a></div>
      <div class="contact-card"><div class="ico">{icon("pin")}</div><h3>Store</h3><p>[[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]]</p></div>
      <div class="contact-card"><div class="ico">{icon("clock")}</div><h3>Hours</h3><p>[[STORE_HOURS]]</p></div>
    </div>
  </div>
</section>'''

# ---------------- Home ----------------
page("index.html", "Meenakshi Medicals | Genuine medicines delivered the same day in [[CITY]]",
     "Meenakshi Medicals is a licensed pharmacy in [[CITY]]. Order genuine medicines with free same-day delivery, and book lab tests with home sample collection.",
     "index.html", HOME)

# ---------------- Contact ----------------
page("contact.html", "Contact Us | Meenakshi Medicals",
     "Contact Meenakshi Medicals, licensed pharmacy in [[CITY]]: address, phone, email and store hours.",
     "contact.html", f'''
<div class="page-head"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> / Contact</div>
  <h1>Contact us</h1>
  <p>We usually reply within one working day.</p>
</div></div>
<section style="padding-top:40px">
  <div class="wrap">
    <div class="contact-grid" style="margin-bottom:18px">
      <div class="contact-card"><div class="ico">{icon("phone")}</div><h3>Call us</h3><a href="tel:[[PHONE]]">[[PHONE]]</a></div>
      <div class="contact-card"><div class="ico">{icon("mail")}</div><h3>Email</h3><a href="mailto:[[EMAIL]]">[[EMAIL]]</a></div>
      <div class="contact-card"><div class="ico">{icon("pin")}</div><h3>Store</h3><p>[[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]]</p></div>
      <div class="contact-card"><div class="ico">{icon("clock")}</div><h3>Hours</h3><p>[[STORE_HOURS]]</p></div>
    </div>
    <div class="two">
      <div class="card">
        <h3>Business details</h3>
        <ul class="contact-list">
          <li><strong>Business name</strong><span>[[LEGAL_ENTITY]]</span></li>
          <li><strong>Address</strong><span>[[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]], India</span></li>
          <li><strong>Drug Licence No.</strong><span>[[DRUG_LICENCE_NO]]</span></li>
          <li><strong>GSTIN</strong><span>[[GSTIN]]</span></li>
        </ul>
      </div>
      <div style="display:grid;gap:18px">
        <div class="card">
          <h3>Order and payment help</h3>
          <p>You can see every order, its status and its invoice in the <a href="[[APP_URL]]" target="_blank" rel="noopener">FastMeds app</a>.
          For questions about an order, delivery, payment or refund, call or email us with your order number.
          Refunds are handled as described in our <a href="refund-policy.html">Cancellation &amp; Refund Policy</a>.</p>
        </div>
        <div class="card">
          <h3>Grievance Officer</h3>
          <p>[[GRIEVANCE_OFFICER]]<br><a href="mailto:[[EMAIL]]">[[EMAIL]]</a> · [[PHONE]]<br>
          We acknowledge complaints within 48 hours and aim to resolve them within 30 days.</p>
        </div>
      </div>
    </div>
  </div>
</section>''')

# ---------------- Privacy ----------------
policy("privacy-policy.html", "Privacy Policy", "how we collect, use and protect your personal data.", '''
<p>This Privacy Policy explains how Meenakshi Medicals, operated by [[LEGAL_ENTITY]], [[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]]
("we", "us", "our"), collects, uses, shares and protects your personal data when you use our website, mobile app or store
(together, our "Services"). We follow the Digital Personal Data Protection Act, 2023, the Information Technology Act, 2000 and the rules made under them.</p>

<h2>1. Information we collect</h2>
<ul>
  <li><strong>Account details:</strong> name, mobile number, email address and password.</li>
  <li><strong>Delivery details:</strong> delivery address, landmark and, if you allow it, your location to help with delivery.</li>
  <li><strong>Health information:</strong> prescriptions you upload, the medicines you order, and lab test bookings, patient details (name, age, gender) and test reports. This is sensitive personal data and we treat it with extra care.</li>
  <li><strong>Order and payment details:</strong> items, invoices and payment status. Card, UPI and bank details are entered on our payment partner's secure page; we do not store your full card number, CVV or UPI PIN.</li>
  <li><strong>Device and usage data:</strong> device type, app version, IP address and pages used, to keep the Services working and secure.</li>
</ul>

<h2>2. How we use your information</h2>
<ul>
  <li>To create and manage your account and process, pack and deliver your orders.</li>
  <li>To let our registered pharmacist verify prescriptions before dispensing, as the law requires.</li>
  <li>To schedule lab sample collection, have your sample tested and share the report with you in the app.</li>
  <li>To process payments, refunds and invoices, and to keep records required by tax and drug laws.</li>
  <li>To send order updates, delivery notifications and, if you agree, refill reminders and offers. You can opt out of promotional messages at any time.</li>
  <li>To prevent fraud, misuse and unauthorised access, and to improve our Services.</li>
</ul>

<h2>3. Who we share it with</h2>
<p>We do not sell your personal data. We share only what is needed with:</p>
<ul>
  <li><strong>Payment partners</strong> (such as Razorpay) to process payments and refunds.</li>
  <li><strong>Delivery staff and courier partners</strong>, who receive your name, phone number and address to deliver your order.</li>
  <li><strong>Our partner diagnostic laboratory and sample collection staff</strong>, who receive the patient details and address needed to collect and test the sample.</li>
  <li><strong>Service providers</strong> that host our systems or send messages for us, under confidentiality obligations.</li>
  <li><strong>Government authorities</strong>, when required by law, such as drug control or tax authorities.</li>
</ul>

<h2>4. How long we keep it</h2>
<p>We keep your data while your account is active and for as long as needed to provide the Services. Prescription and
sales records are kept for the periods required by the Drugs and Cosmetics Rules and tax laws, after which they are deleted or anonymised.</p>

<h2>5. Security</h2>
<p>We protect your data with encrypted connections (HTTPS), access controls and limited staff access on a need-to-know basis.
No system is completely secure, but we work to protect your data and will inform you and the authorities of a breach as required by law.</p>

<h2>6. Your rights</h2>
<p>You can ask to access, correct or delete your personal data, withdraw consent for optional uses, or nominate someone to act for you.
Contact us at <a href="mailto:[[EMAIL]]">[[EMAIL]]</a>. Some records must be kept by law even if you close your account.</p>

<h2>7. Cookies</h2>
<p>Our website uses essential cookies to keep you signed in and your cart working. You can block cookies in your browser, but some features may stop working.</p>

<h2>8. Children</h2>
<p>Our Services are meant for adults aged 18 and above. Orders for children must be placed by a parent or guardian.</p>

<h2>9. Changes to this policy</h2>
<p>We may update this policy from time to time. The latest version is always on this page with its "Last updated" date.</p>

<h2>10. Grievance Officer</h2>
<p>[[GRIEVANCE_OFFICER]], Meenakshi Medicals, [[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]].<br>
Email: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> · Phone: [[PHONE]]<br>
We acknowledge complaints within 48 hours and resolve them within 30 days.</p>
''')

# ---------------- Terms ----------------
policy("terms.html", "Terms & Conditions", "the terms for using our website, app and services.", '''
<p>These Terms &amp; Conditions ("Terms") apply to your use of the website, mobile app and services of Meenakshi Medicals,
operated by [[LEGAL_ENTITY]], [[ADDRESS]], [[CITY]], [[STATE]] – [[PINCODE]] ("we", "us"). By using our Services or placing an order, you agree to these Terms.</p>

<h2>1. Eligibility and account</h2>
<ul>
  <li>You must be 18 years or older and able to enter into a binding contract under Indian law.</li>
  <li>You are responsible for the accuracy of the details you give us and for keeping your login secure.</li>
</ul>

<h2>2. Prescription medicines</h2>
<ul>
  <li>Prescription medicines are dispensed only against a valid prescription from a registered medical practitioner, verified by our registered pharmacist.</li>
  <li>We may ask for the original prescription at delivery, reduce quantities, or decline an order if the prescription is unclear, invalid, expired or does not support the order.</li>
  <li>We do not sell narcotic drugs, psychotropic substances or other medicines that cannot legally be sold online.</li>
  <li>Information on our website and app is for general awareness only and is not medical advice. Always consult your doctor.</li>
</ul>

<h2>3. Lab tests</h2>
<ul>
  <li>Lab tests booked through us are processed by [[LAB_PARTNER]]. Sample collection is at your address or at our centre, in the slot you choose.</li>
  <li>Please follow the preparation shown for each test (for example, fasting). Results may be affected if preparation is not followed, and a repeat sample may be needed.</li>
  <li>Report times shown are typical and may be longer for some tests. Reports are for your doctor to interpret and are not a diagnosis.</li>
</ul>

<h2>4. Products, prices and payment</h2>
<ul>
  <li>All prices are in Indian Rupees (₹) and are the MRP inclusive of GST, unless a discount is shown. The final payable amount, including any delivery charge, is shown before you confirm your order.</li>
  <li>Product images are for illustration; the brand, strength and pack you receive will match your order. Packaging may differ.</li>
  <li>Prices and availability can change. If an item becomes unavailable or a price was shown in error, we will contact you and you may cancel for a full refund.</li>
  <li>Online payments are processed securely by our payment partner. Cash on delivery may be offered for selected orders and areas.</li>
</ul>

<h2>5. Orders</h2>
<p>An order is confirmed when we accept it after any prescription check. We may cancel orders that are suspected to be fraudulent, are for resale, or that we cannot fulfil legally.
Cancellations and refunds follow our <a href="refund-policy.html">Cancellation &amp; Refund Policy</a>, and delivery follows our <a href="shipping-policy.html">Shipping &amp; Delivery Policy</a>.</p>

<h2>6. Proper use</h2>
<p>You agree not to misuse the Services, upload false or altered prescriptions, interfere with our systems, or use them for any unlawful purpose.
Uploading a forged prescription may be reported to the authorities.</p>

<h2>7. Intellectual property</h2>
<p>The Meenakshi Medicals name, logo and content on our website and app belong to us or our licensors and may not be copied without permission.
Product names and brands belong to their respective owners.</p>

<h2>8. Limitation of liability</h2>
<p>To the extent permitted by law, our liability for any order is limited to the amount you paid for that order. We are not liable for any loss caused by
misuse of medicines, use against medical advice, or events beyond our reasonable control.</p>

<h2>9. Governing law</h2>
<p>These Terms are governed by the laws of India. Courts at [[CITY]], [[STATE]] have exclusive jurisdiction.</p>

<h2>10. Contact</h2>
<p>Questions about these Terms: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> · [[PHONE]].</p>
''')

# ---------------- Refund ----------------
policy("refund-policy.html", "Cancellation & Refund Policy", "how cancellations, returns and refunds work.", '''
<p>We want you to be happy with every order. This policy explains when you can cancel or return a medicine order or a lab test booking, and how refunds are paid.</p>

<h2>1. Cancelling an order</h2>
<ul>
  <li><strong>Waiting for confirmation:</strong> you can cancel from the app (My Orders → your order → Cancel) until our pharmacist confirms the order. You get a full refund.</li>
  <li><strong>Confirmed but not yet dispatched:</strong> call or email us and we will cancel it if it has not been dispatched. You get a full refund.</li>
  <li><strong>After dispatch:</strong> the order can no longer be cancelled; you may refuse it at the door, and any refund follows section 3.</li>
  <li><strong>Cancelled by us:</strong> if an item is out of stock or cannot be delivered to your area, we cancel the order (or the affected items) and refund you in full for those items.</li>
  <li><strong>Prescription not accepted:</strong> prescription orders are paid first. If our pharmacist finds the prescription wrong or not valid, the order is cancelled and what you paid is refunded less [[RX_REJECTION_CHARGE]] transaction charges. You are told this at checkout before you pay.</li>
</ul>

<h2>2. Returns</h2>
<p>For safety reasons, medicines cannot be returned once delivered, except in these cases, reported within <strong>48 hours</strong> of delivery:</p>
<ul>
  <li>You received a wrong product, strength or quantity.</li>
  <li>The product was damaged, leaking or tampered with.</li>
  <li>The product was expired or close to expiry (less than [[MIN_EXPIRY_MONTHS]] months of shelf life) at delivery.</li>
</ul>
<p>Please keep the product in its original packaging with the invoice and share a photo with us at <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> or [[PHONE]].
Refrigerated medicines, opened or used products, and products bought on a valid prescription that was dispensed correctly cannot be returned.</p>

<h2>3. Refunds</h2>
<table>
  <tr><th>Situation</th><th>Refund</th></tr>
  <tr><td>Order cancelled before dispatch</td><td>Full amount paid</td></tr>
  <tr><td>Prescription not accepted by our pharmacist</td><td>Amount paid, less [[RX_REJECTION_CHARGE]] transaction charges</td></tr>
  <tr><td>Item out of stock or undeliverable</td><td>Full amount for those items</td></tr>
  <tr><td>Wrong, damaged or expired item (approved return)</td><td>Full amount for those items, or a replacement if you prefer</td></tr>
</table>
<ul>
  <li>Approved refunds are started within <strong>2 working days</strong>.</li>
  <li>Online payments are refunded to the <strong>original payment method</strong> (UPI, card, net banking or wallet). Your bank or card issuer usually credits the amount within <strong>5–7 working days</strong>.</li>
  <li>Any amount paid from your Meenakshi Medicals app wallet is credited back to that wallet straight away.</li>
  <li>For cash-on-delivery orders, we refund to your bank account or UPI ID after confirming the details with you.</li>
</ul>

<h2>4. Lab test bookings</h2>
<ul>
  <li>You can cancel a lab test booking in the app (Lab bookings → your booking → Cancel) any time <strong>before the sample is collected</strong>. If you paid online, you get a full refund.</li>
  <li>Once the sample has been collected, the booking cannot be cancelled or refunded, because the test has started.</li>
  <li>If we cannot collect the sample at your slot, or the sample cannot be tested (for example, it was damaged), we will rebook a new collection free of charge or refund you in full, as you prefer.</li>
  <li>Lab test refunds follow the same timelines as in section 3.</li>
</ul>

<h2>5. Contact</h2>
<p>For cancellations, returns or refund status: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> · [[PHONE]] ([[STORE_HOURS]]). Please mention your order number.</p>
''')

# ---------------- Shipping ----------------
policy("shipping-policy.html", "Shipping & Delivery Policy", "where we deliver, timelines and charges.", '''
<p>This policy explains how Meenakshi Medicals delivers medicine orders. We aim to deliver every order within [[CITY]] on the same day.</p>

<h2>1. Where we deliver</h2>
<p>We currently deliver within [[DELIVERY_AREA]]. You can check whether we deliver to your address by entering your pincode in our app or website, or by calling us.</p>

<h2>2. Delivery timelines</h2>
<table>
  <tr><th>Order type</th><th>Usual delivery time</th></tr>
  <tr><td>Orders within [[CITY]] (own delivery staff)</td><td>[[LOCAL_DELIVERY_TIME]]</td></tr>
  <tr><td>Orders outside [[CITY]] (courier partner)</td><td>[[COURIER_DELIVERY_TIME]]</td></tr>
</table>
<p>Prescription orders are packed and dispatched after our pharmacist verifies the prescription. Timelines can be longer on Sundays,
public holidays, or because of weather or other events outside our control. We will keep you informed if your order is delayed.</p>

<h2>3. Delivery charges</h2>
<p>[[DELIVERY_CHARGES]]. If this ever changes, any delivery charge will be shown clearly before you pay.</p>

<h2>4. Tracking and handover</h2>
<ul>
  <li>You receive order updates in the app and by SMS/notification, and can track deliveries made by our own staff.</li>
  <li>Please check the package at delivery. We may ask to see the original prescription for prescription medicines.</li>
  <li>If no one is available, our delivery staff will call you and try again. Orders not delivered after repeated attempts are cancelled and refunded as per our <a href="refund-policy.html">Cancellation &amp; Refund Policy</a>.</li>
</ul>

<h2>5. Cold-chain products</h2>
<p>Medicines that must be kept cold (such as insulin and some vaccines) are packed in insulated boxes with ice packs and delivered quickly.
Please store them in a refrigerator as soon as you receive them.</p>

<h2>6. Lab sample collection</h2>
<p>Lab tests are not shipped. For home collection, our sample collection staff visit your address in the date and time slot you booked.
If they are delayed, we will call you. Reports are delivered digitally in the app.</p>

<h2>7. Contact</h2>
<p>Delivery questions: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> · [[PHONE]].</p>
''')

print("built", sorted(p.name for p in OUT.glob("*.html")))
