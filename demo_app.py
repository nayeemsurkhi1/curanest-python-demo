import os
import django
from html import escape

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from asgiref.sync import sync_to_async
from fastapi import Request
from nicegui import app, ui
from enquiries.models import ConsultationEnquiry

# Python-authored NiceGUI page. The browser renders the markup and CSS.
ui.colors(primary="#214d35", secondary="#f8f6ef", accent="#c7a45b")

LOGO = "https://curanestwellness.com/assets/curanest-logo-CLrddbc1.png"
HERO = "https://curanestwellness.com/assets/hero-clinic-t8NcyIZn.jpg"
FOUNDER = "https://curanestwellness.com/assets/founder-oqTRsAtt.jpg"
WA = "https://wa.me/919036093733"
PAY = "https://rzp.io/rzp/l94Elh9S"

SERVICES = [
    ("Acupuncture Therapy", "🪡", "Restore energy flow and relieve chronic pain through precise needle therapy.", "service-acupuncture-D83VNT9b.jpg"),
    ("Hijama / Cupping Therapy", "🫙", "Explore traditional cupping practice and discuss safety and suitability.", "service-hijama-DCMzzGAR.jpg"),
    ("Nutrition & Diet Planning", "🥗", "Personalized diet plans designed for your body, lifestyle and goals.", "service-nutrition-CyqTPT2n.jpg"),
    ("Acupressure Therapy", "✋", "Pressure-point practices to support relaxation and pain management.", "service-acupressure-CAAD_W1T.jpg"),
    ("Emotional Healing & Counselling", "🧘", "Supportive conversations and lifestyle practices for emotional wellbeing.", "service-emotional-O8begtpU.jpg"),
    ("Moxa Therapy", "🔥", "Learn about traditional moxibustion and relevant precautions.", "service-moxa-CzZ8KBRw.jpg"),
    ("Seed Therapy", "🌱", "Non-invasive seed-based stimulation of acupressure points.", None),
    ("Magnet Therapy", "🧲", "Explore magnet-based complementary wellness practices.", None),
    ("Colour Therapy", "🎨", "A colour-based complementary wellness approach.", None),
    ("Disease Reversal Programs", "♻️", "Structured lifestyle support for people managing ongoing health conditions.", None),
    ("Hormonal Wellness Guidance", "⚖️", "Nutrition and lifestyle guidance for hormonal health conversations.", None),
    ("Lifestyle & Wellness Coaching", "✨", "Long-term coaching to build sustainable everyday habits.", None),
]
CONDITIONS = [("🌸","PCOD / PCOS"),("🦋","Thyroid Imbalance"),("🩸","Diabetes"),("🫀","Fatty Liver"),("⚖️","Obesity & Weight Gain"),("🌀","Hormonal Imbalance"),("🧠","Stress & Anxiety"),("🌙","Fatigue"),("📅","Irregular Periods"),("🌿","Gut Health Issues"),("🏃","Lifestyle Disorders"),("💚","Chronic Health Problems")]
WHY = [("🌱","Root Cause Focus","Understand lifestyle factors and discuss appropriate next steps."),("💊","Complementary Wellness","Explore complementary options alongside appropriate medical care."),("👤","Personalized Care","Conversations shaped around your needs, preferences and goals."),("🕊️","Holistic Approach","Consider body, mind, emotions and everyday habits together."),("📈","Sustainable Habits","Focus on practical changes that can fit into daily life."),("💚","Emotional Support","A supportive space to discuss stress and wellbeing.")]
STORIES = [
    ("Priya R.","Bangalore","Acupuncture","PCOS Reversed — Regular Cycles in 3 Months","Periods regular, bloating gone, energy restored","My periods became regular within 3 months. Aafreen ma'am's approach changed my life. I feel lighter, happier and truly healed.","Feb 2025"),
    ("Saira M.","Bangalore","Nutrition","Thyroid Healed — Medicine-Free in 6 Months","Thyroid balanced naturally, no more dependency","I had given up hope on healing my thyroid naturally. CURANEST showed me the way without dependence on medicines. Forever grateful.","Mar 2025"),
    ("Ananya S.","Bangalore","Nutrition","12 Kg Lost — Sustainable Weight Loss in 4 Months","Lost 12 kg naturally, confidence skyrocketed","I lost 12 kg naturally in 4 months through CURANEST's holistic plan. No crash diets, just real healing. I have never felt more confident and energetic.","Apr 2025"),
    ("Meera K.","Bangalore","Acupuncture","Migraines Gone — 80% Reduction in 2 Months","Chronic migraines reduced, productivity restored","My chronic migraines reduced by 80% in just 2 months. The acupuncture sessions and diet plan worked like magic. I finally have my life back.","Jun 2025"),
    ("Divya N.","Bangalore","Hijama","Diabetes Controlled — HbA1c 8.2 → 6.0 in 5 Months","Sugar levels stabilized naturally, medication reduced","My diabetes HbA1c dropped from 8.2 to 6.0 in 5 months without increasing medication. The natural approach at CURANEST truly works.","Aug 2025"),
    ("Lakshmi P.","Bangalore","Acupressure","Anxiety Resolved — Peaceful Sleep Restored","Anxiety melted away, deep sleep returned","After years of anxiety and poor sleep, I finally feel calm and rested. The emotional wellness sessions combined with acupuncture transformed my mental health completely.","Oct 2025"),
    ("Ayesha R.","Bangalore","Hijama","Back Pain Gone — Mobility Restored in 6 Weeks","Chronic back pain relieved, energy renewed","Years of chronic back pain disappeared after just 6 weeks of hijama therapy at CURANEST. Aafreen ma'am's care is truly a blessing — I move freely again.","Nov 2025"),
]
FAQ = [
    ("Is acupuncture painful?","Experiences vary. Ask a trained practitioner about the procedure, risks and suitability for your circumstances."),
    ("Can PCOS be managed naturally?","Nutrition and lifestyle may support general wellbeing, but PCOS requires appropriate medical assessment and ongoing care."),
    ("How does hijama therapy help?","Hijama is a traditional cupping practice. Discuss hygiene, risks, contraindications and suitability with a qualified practitioner."),
    ("Can diabetes improve naturally?","Nutrition and lifestyle can support diabetes management. Never stop or change prescribed medication without your treating clinician."),
    ("Do you provide online consultation?","Ask the CuraNest team about current online and in-clinic availability."),
    ("How long does healing take?","There is no single timeline; outcomes vary by person and condition. Seek individualized advice from a qualified clinician."),
    ("Is the diet plan personalized?","Ask the team how plans are tailored to health needs, preferences and any clinician advice."),
    ("What therapies are included?","Acupuncture, hijama, acupressure, nutrition, moxa, seed, magnet and colour therapy, and emotional wellness coaching."),
]
BLOGS = [("🌿","Natural Ways to Manage PCOS"),("🪡","Benefits of Acupuncture Therapy"),("🩸","Diabetes Reversal Naturally"),("⚖️","Hormonal Balance Through Nutrition"),("🧘","Stress Management Naturally"),("🦋","Thyroid Wellness Guide"),("🫙","Hijama Therapy Benefits"),("✨","Lifestyle Changes for Better Health")]

def cards(items, cls=""):
    return "".join(items)

def service_cards():
    out = []
    for title, emoji, desc, image in SERVICES:
        media = f'<img src="https://curanestwellness.com/assets/{image}" alt="{escape(title)}" loading="lazy">' if image else f'<div class="service-placeholder">{emoji}</div>'
        out.append(f'<article class="service-card">{media}<div class="service-copy"><span class="eyebrow">HOLISTIC WELLNESS</span><h3>{escape(title)}</h3><p>{escape(desc)}</p><a href="#contact">VIEW THIS THERAPY ↗</a></div></article>')
    return "".join(out)

def condition_cards():
    return "".join(f'<div class="condition"><span>{e}</span><b>{escape(t)}</b></div>' for e,t in CONDITIONS)

def why_cards():
    return "".join(f'<article class="why-card"><span>{e}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></article>' for e,t,d in WHY)

def story_cards():
    return "".join(f'<article class="story"><div class="stars">★★★★★</div><small>{escape(cat)} · {escape(city)}</small><h3>{escape(title)}</h3><b>{escape(sub)}</b><blockquote>“{escape(quote)}”</blockquote><small>{escape(name)} · Reviewed {escape(date)}</small></article>' for name,city,cat,title,sub,quote,date in STORIES)

def faq_items():
    return "".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in FAQ)

def blog_cards():
    return "".join(f'<article class="blog-card"><span>{e}</span><small>CURANEST BLOG</small><h3>{escape(t)}</h3><a href="#contact">READ THIS WELLNESS ARTICLE →</a></article>' for e,t in BLOGS)

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
:root{--forest:#173e2b;--forest2:#214d35;--gold:#c49b52;--cream:#f7f5ef;--ink:#1d3025;--muted:#68756d}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:88px}body{margin:0!important;background:#fff!important;color:var(--ink);font-family:'DM Sans',sans-serif!important}body:has(.cn-site) .nicegui-content{padding:0!important;max-width:none!important}
.cn-site{width:100%;overflow:hidden;background:white}.announcement{background:var(--forest);color:#fff;text-align:center;padding:10px 16px;font-size:12px;letter-spacing:.04em}.announcement a{color:#f3d69b;font-weight:700;margin-left:8px}
.site-header{height:82px;display:flex;align-items:center;justify-content:space-between;padding:0 max(calc((100vw - 1200px)/2),5%);background:#fff;position:sticky;top:0;z-index:20;box-shadow:0 2px 18px #173e2b0c}.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--forest)}.brand img{width:54px;height:54px;object-fit:contain}.brand strong{display:block;font:700 26px 'Playfair Display',serif}.brand small{display:block;font-size:9px;letter-spacing:.22em;color:#9b783b}.nav{display:flex;align-items:center;gap:25px}.nav a{font-size:12px;font-weight:600;color:#294332;text-decoration:none}.nav a:hover{color:#b58a42}.nav-cta,.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:4px;padding:14px 22px;background:var(--forest2);color:#fff!important;text-decoration:none;font-size:12px;font-weight:700;letter-spacing:.04em;border:1px solid var(--forest2);cursor:pointer}.nav-cta{padding:12px 18px}.menu-toggle{display:none}
.hero{min-height:620px;display:grid;grid-template-columns:1.05fr .95fr;background:var(--forest);position:relative}.hero-copy{padding:90px max(7vw,30px) 80px max(calc((100vw - 1200px)/2),7vw);display:flex;flex-direction:column;align-items:flex-start;justify-content:center;color:white}.eyebrow{font-size:10px;letter-spacing:.24em;font-weight:700;color:#b68b47}.hero h1{font:600 clamp(42px,5vw,66px)/1.12 'Playfair Display',serif;margin:18px 0;color:#fff;max-width:680px}.hero h1 em{font-style:normal;color:#dfc18a}.hero p{font-size:15px;line-height:1.9;color:#e2e9e3;max-width:580px}.checks{display:flex;gap:10px 18px;flex-wrap:wrap;margin:14px 0 26px;font-size:12px;color:#f3e8d2}.hero-actions{display:flex;gap:12px;flex-wrap:wrap}.btn.gold{background:var(--gold);border-color:var(--gold);color:#1b3425!important}.btn.outline{background:transparent;border-color:#d9d2be;color:#fff!important}.hero-photo{background:linear-gradient(90deg,#173e2b25,#173e2b20),url('"""+HERO+"""') center/cover;min-height:620px;display:flex;align-items:flex-end;justify-content:flex-end;padding:35px}.hero-note{background:#fffdf7ed;padding:22px 28px;max-width:260px;text-align:center;color:var(--forest);font:italic 19px 'Playfair Display',serif}
section{padding:88px 24px}.wrap{max-width:1160px;margin:0 auto}.section-head{text-align:center;max-width:760px;margin:0 auto 48px}.section-head .eyebrow{display:block;margin-bottom:14px}.section-head h2{font:600 clamp(32px,4vw,44px)/1.2 'Playfair Display',serif;color:var(--forest);margin:0 0 15px}.section-head p{font-size:14px;line-height:1.8;color:var(--muted)}.ornament{color:var(--gold);font-size:22px;margin-top:14px}
.intro{background:var(--cream)}.intro-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:70px;align-items:center}.founder{width:100%;height:520px;object-fit:cover;border-radius:3px}.intro h2{font:600 42px/1.2 'Playfair Display',serif;color:var(--forest);margin:14px 0}.intro p{font-size:14px;line-height:1.95;color:var(--muted)}.stats{display:flex;gap:45px;margin-top:28px}.stats strong{display:block;font:600 27px 'Playfair Display',serif;color:var(--forest)}.stats small{font-size:11px;color:var(--muted)}
.consult{background:#fff}.consult-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:55px;align-items:start}.price-card{background:var(--cream);padding:42px;border:1px solid #e8ddc5;text-align:center}.price-card h3{font:600 24px 'Playfair Display',serif;color:var(--forest)}.price{font:700 62px 'Playfair Display',serif;color:var(--forest);margin:10px}.price-card p{font-size:13px;color:var(--muted)}.steps{display:grid;grid-template-columns:1fr 1fr;gap:25px}.step{display:flex;gap:15px}.step-num{width:38px;height:38px;flex:0 0 38px;border:1px solid var(--gold);border-radius:50%;display:grid;place-items:center;color:#a47a34;font:600 17px 'Playfair Display',serif}.step h3{font:600 18px 'Playfair Display',serif;color:var(--forest);margin:0 0 8px}.step p{font-size:12px;line-height:1.7;color:var(--muted);margin:0}
.services{background:var(--cream)}.service-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.service-card{background:#fff;box-shadow:0 8px 30px #173e2b0b;overflow:hidden;transition:.25s}.service-card:hover{transform:translateY(-4px);box-shadow:0 14px 32px #173e2b17}.service-card img{width:100%;height:210px;object-fit:cover}.service-placeholder{height:210px;background:#e8eadf;display:grid;place-items:center;font-size:54px}.service-copy{padding:24px}.service-copy .eyebrow{font-size:9px}.service-copy h3{font:600 22px 'Playfair Display',serif;color:var(--forest);margin:9px 0}.service-copy p{font-size:12px;line-height:1.8;color:var(--muted);min-height:62px}.service-copy a,.blog-card a{font-size:10px;font-weight:700;letter-spacing:.1em;color:#a47a34;text-decoration:none}
.conditions{background:#fff}.condition-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:15px}.condition{border:1px solid #e8e8df;padding:19px 15px;display:flex;align-items:center;gap:12px;background:#fff}.condition span{font-size:23px}.condition b{font-size:12px;color:var(--forest)}
.why{background:var(--forest);color:#fff}.why .section-head h2{color:#fff}.why .section-head p{color:#d9e2da}.why-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.why-card{padding:28px;border:1px solid #ffffff2c;background:#ffffff08}.why-card span{font-size:28px}.why-card h3{font:600 21px 'Playfair Display',serif;color:#fff}.why-card p{font-size:12px;line-height:1.8;color:#dbe5dc}
.results{background:var(--cream)}.result-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.result{background:white;padding:25px;text-align:center;border-bottom:2px solid var(--gold)}.result h3{font:600 18px 'Playfair Display',serif;color:var(--forest)}.result p{font-size:12px;line-height:1.7;color:var(--muted)}
.stories{background:#fff}.story-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.story{border:1px solid #e9e6dd;padding:25px;background:#fff}.stars{color:#bd9146;letter-spacing:3px;margin-bottom:14px}.story small{font-size:10px;color:#8b948c}.story h3{font:600 20px/1.3 'Playfair Display',serif;color:var(--forest)}.story b{font-size:11px;color:#56665a}.story blockquote{font:italic 13px/1.8 'Playfair Display',serif;color:#58645b;margin:17px 0}
.videos{background:var(--forest);color:#fff;text-align:center}.videos h2{font:600 40px 'Playfair Display',serif}.videos p{color:#dbe5dc;font-size:14px}.videos a{color:#f1d9a8}
.faq{background:var(--cream)}.faq-list{max-width:850px;margin:auto}.faq details{background:#fff;border-bottom:1px solid #e8e1d2;padding:19px 22px}.faq summary{font:600 16px 'Playfair Display',serif;color:var(--forest);cursor:pointer}.faq details p{font-size:13px;line-height:1.8;color:var(--muted)}
.blog{background:#fff}.blog-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.blog-card{background:var(--cream);padding:25px;min-height:210px}.blog-card span{display:block;font-size:32px;margin-bottom:20px}.blog-card small{font-size:9px;letter-spacing:.16em;color:#a47a34}.blog-card h3{font:600 19px 'Playfair Display',serif;color:var(--forest);min-height:55px}
.contact{background:var(--forest);color:#fff}.contact .section-head h2{color:#fff}.contact .section-head p{color:#dbe5dc}.contact-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.contact-card{padding:28px;border:1px solid #ffffff35;text-align:center}.contact-card span{font-size:27px;color:#e0c48f}.contact-card h3{font:600 20px 'Playfair Display',serif}.contact-card a,.contact-card p{font-size:12px;color:#e1e9e2;text-decoration:none}
.lead{background:var(--cream)}.lead-box{max-width:900px;margin:auto;background:#fff;padding:40px;box-shadow:0 12px 45px #173e2b0c}.lead-form{display:grid;grid-template-columns:1fr 1fr;gap:14px}.lead-form input,.lead-form select,.lead-form textarea{width:100%;padding:15px;border:1px solid #dddcd3;background:#fff;font:13px 'DM Sans',sans-serif;border-radius:2px}.lead-form textarea{grid-column:1/-1;min-height:90px}.lead-form button{grid-column:1/-1}.lead-form .consent{grid-column:1/-1;font-size:11px;color:var(--muted)}#form-status{font-size:12px;color:var(--forest);text-align:center}
footer{background:#0d281b;color:#dce5dc;padding:45px 24px}.footer-inner{max-width:1160px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:25px;flex-wrap:wrap}.footer-inner p{font-size:11px}.footer-links{display:flex;gap:18px;flex-wrap:wrap}.footer-links a{font-size:11px;color:#dce5dc;text-decoration:none}.wa-float{position:fixed;right:24px;bottom:22px;z-index:30;background:#16864b;color:#fff;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;text-decoration:none;font-size:25px;box-shadow:0 5px 20px #0003}
@media(max-width:900px){.nav{gap:12px}.nav a{font-size:10px}.hero-copy{padding:65px 30px}.service-grid{grid-template-columns:repeat(2,1fr)}.intro-grid{gap:35px}.condition-grid{grid-template-columns:repeat(3,1fr)}.result-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:650px){.site-header{height:70px;padding:0 18px}.brand img{width:45px;height:45px}.brand strong{font-size:22px}.nav{display:none}.menu-toggle{display:block;border:0;background:transparent;color:var(--forest);font-size:25px}.hero{grid-template-columns:1fr}.hero-copy{padding:65px 24px}.hero h1{font-size:43px}.hero-photo{min-height:330px}.intro-grid,.consult-grid{grid-template-columns:1fr}.founder{height:360px}.stats{gap:22px}.steps{grid-template-columns:1fr}.service-grid,.why-grid,.story-grid{grid-template-columns:1fr}.condition-grid{grid-template-columns:repeat(2,1fr)}.result-grid{grid-template-columns:1fr 1fr}.blog-grid{grid-template-columns:1fr 1fr}.contact-grid{grid-template-columns:1fr}.lead-box{padding:24px 18px}.lead-form{grid-template-columns:1fr}.lead-form textarea,.lead-form button,.lead-form .consent{grid-column:1}.section-head{margin-bottom:32px}section{padding:65px 18px}}
"""

HTML = f"""
<div class="cn-site">
<div class="announcement">🌿 Book Your Personalized 1-2-1 Consultation at Just ₹499 — Limited Slots <a href="{PAY}" target="_blank" rel="noopener">BOOK NOW ↗</a></div>
<header class="site-header"><a class="brand" href="#home"><img src="{LOGO}" alt="CuraNest logo"><span><strong>CuraNest</strong><small>HOLISTIC HEALTH HUB</small></span></a><nav class="nav">{''.join(f'<a href="#{i}">{n}</a>' for n,i in [('Home','home'),('About','about'),('Services','services'),('Consultation','consultation'),('Testimonials','testimonials'),('Blog','blog'),('Contact','contact')])}</nav><a class="nav-cta" href="#consultation">BOOK CONSULTATION</a><button class="menu-toggle" onclick="document.querySelector('.mobile-nav').classList.toggle('open')" aria-label="Open menu">☰</button></header>
<nav class="mobile-nav"><a href="#home">Home</a><a href="#about">About</a><a href="#services">Services</a><a href="#consultation">Consultation</a><a href="#testimonials">Testimonials</a><a href="#blog">Blog</a><a href="#contact">Contact</a></nav>
<section class="hero" id="home"><div class="hero-copy"><span class="eyebrow">✦ HEAL • BALANCE • TRANSFORM</span><h1>Reverse Lifestyle Diseases <em>Naturally Without Medicines</em></h1><p>Heal your body naturally through Acupuncture, Nutrition, Hijama, Acupressure &amp; Holistic Wellness guidance by CURANEST Holistic Health Hub.</p><div class="checks"><span>✓ Root Cause Healing</span><span>✓ Personalized Plans</span><span>✓ Natural Therapies</span><span>✓ Emotional Support</span><span>✓ Medicine-Free Focus</span></div><div class="hero-actions"><a class="btn gold" href="#consultation">BOOK FREE CONSULTATION</a><a class="btn outline" href="{WA}" target="_blank" rel="noopener">CHAT ON WHATSAPP</a></div></div><div class="hero-photo"><div class="hero-note">Natural Healing • Real Results • Sustainable Wellness</div></div></section>
<section class="lead" id="guidance"><div class="lead-box"><div class="section-head"><span class="eyebrow">FREE WELLNESS GUIDANCE</span><h2>Start Your Healing Journey Today</h2><p>Share your details and the CuraNest team can follow up about consultation options.</p><div class="ornament">✦</div></div><form class="lead-form" id="lead-form"><input name="name" placeholder="Full Name" required maxlength="120"><input name="phone" placeholder="Phone Number" required maxlength="30"><input name="city" placeholder="City" required maxlength="100"><input name="email" type="email" placeholder="Email Address"><input name="message" placeholder="Health Concern" required maxlength="1000"><select name="preference"><option>Online</option><option>In-Clinic (Bangalore)</option><option>Phone Call</option></select><label class="consent"><input type="checkbox" name="consent" required> I agree to be contacted about this enquiry. Please do not submit emergency or sensitive medical information through this demo.</label><button class="btn" type="submit">GET FREE WELLNESS GUIDANCE →</button><p id="form-status" aria-live="polite"></p></form><p style="text-align:center;font-size:10px;color:#7b857d">100% Private • You'll be redirected to WhatsApp after the enquiry is submitted.</p></div></section>
<section class="intro" id="about"><div class="wrap intro-grid"><img class="founder" src="{FOUNDER}" alt="Aafreen Jahan, founder of CuraNest" loading="lazy"><div><span class="eyebrow">ABOUT CURANEST</span><h2>True healing begins when body, mind &amp; energy are treated together</h2><p>At CURANEST, we believe true healing begins when the body, mind, emotions, and energy are treated together in a holistic way.</p><p>Founded by Aafreen Jahan — Acupuncturist &amp; Nutritionist, CURANEST is dedicated to helping people achieve better health naturally through holistic therapies, nutrition guidance, emotional wellness support, and lifestyle transformation.</p><p>We focus on healing the root cause instead of only managing symptoms.</p><div class="stats"><div><strong>5000+</strong><small>Lives Touched</small></div><div><strong>12+</strong><small>Therapies</small></div><div><strong>95%</strong><small>Satisfaction</small></div></div></div></div></section>
<section class="consult" id="consultation"><div class="wrap"><div class="section-head"><span class="eyebrow">PERSONALIZED SESSION</span><h2>1-2-1 Holistic Consultation</h2><p>A focused 1-on-1 session to understand your body, mind &amp; lifestyle and discuss a suitable path forward.</p><div class="ornament">✦</div></div><div class="consult-grid"><div class="price-card"><h3>Special Price</h3><div class="price">₹499</div><p>45–60 Minute Session</p><p><i>“Your transformation begins with the right guidance.”</i></p><a class="btn gold" href="{PAY}" target="_blank" rel="noopener">BOOK CONSULTATION ↗</a><p>Limited Slots Available</p></div><div><h3 style="font:600 25px 'Playfair Display';color:var(--forest)">What Happens In Your Session</h3><div class="steps">{''.join(f'<div class="step"><span class="step-num">{n}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for n,t,d in [('1','Detailed Discussion','We discuss your health concerns, medical history, sleep, stress, eating habits & goals.'),('2','Root Cause Assessment','Explore possible contributing factors using nutrition, lifestyle and holistic wellness principles.'),('3','Personalized Healing Plan','Discuss individualized diet, lifestyle and wellness guidance.'),('4','Acupressure & Natural Guidance','Discuss simple wellness practices and appropriate precautions.'),('5','Mind & Emotional Support','Discuss stress reduction, emotional wellbeing and mindset.'),('6','Next Steps & Handholding','Agree on a roadmap and when to seek further clinical advice.')])}</div></div></div></div></section>
<section class="services" id="services"><div class="wrap"><div class="section-head"><span class="eyebrow">WHAT WE OFFER</span><h2>Our Holistic Healing Services</h2><p>A complete suite of traditional and modern wellness services. Ask a qualified practitioner about suitability, risks and limitations.</p><div class="ornament">✦</div></div><div class="service-grid">{service_cards()}</div></div></section>
<section class="conditions"><div class="wrap"><div class="section-head"><span class="eyebrow">WE SUPPORT YOU</span><h2>Health Conditions We Support Naturally</h2><div class="ornament">✦</div></div><div class="condition-grid">{condition_cards()}</div></div></section>
<section class="why"><div class="wrap"><div class="section-head"><span class="eyebrow">WHY CURANEST</span><h2>Why People Trust CuraNest</h2><p>Personalized, supportive wellness conversations with an emphasis on sustainable habits.</p><div class="ornament">✦</div></div><div class="why-grid">{why_cards()}</div></div></section>
<section class="results"><div class="wrap"><div class="section-head"><span class="eyebrow">REAL RESULTS</span><h2>Natural Healing • Real Results</h2><div class="ornament">✦</div></div><div class="result-grid">{''.join(f'<article class="result"><h3>{t}</h3><p>{d}</p></article>' for t,d in [('Weight Loss Journey','Lost 14 kg naturally in 6 months without crash diets.'),('Hormonal Recovery','Regular cycles restored, hormones rebalanced naturally.'),('Diabetes Improvement','HbA1c dropped from 8.4 → 6.1 in 5 months.'),('Emotional Wellness','Anxiety reduced, sleep restored, mind at peace.')])}</div><p style="font-size:10px;color:#727d73;text-align:center;margin-top:20px">Website-reported outcomes; individual results vary. These claims are not medical advice or a guarantee of treatment outcomes.</p></div></section>
<section class="stories" id="testimonials"><div class="wrap"><div class="section-head"><span class="eyebrow">REAL STORIES</span><h2>What Our Clients Say</h2><p>Client stories displayed on the CuraNest reference website. Verify consent and authenticity before using testimonials in advertising.</p><div class="ornament">✦</div></div><div class="story-grid">{story_cards()}</div></div></section>
<section class="videos"><div class="wrap"><span class="eyebrow">WATCH &amp; LEARN</span><h2>Healing &amp; Wellness Videos</h2><p>Free educational videos on natural healing, nutrition and holistic wellness.</p><a href="https://www.youtube.com/" target="_blank" rel="noopener">VISIT OUR YOUTUBE CHANNEL →</a></div></section>
<section class="faq"><div class="wrap"><div class="section-head"><span class="eyebrow">YOUR QUESTIONS</span><h2>Frequently Asked Questions</h2><div class="ornament">✦</div></div><div class="faq-list">{faq_items()}</div></div></section>
<section class="blog" id="blog"><div class="wrap"><div class="section-head"><span class="eyebrow">READ &amp; LEARN</span><h2>Health &amp; Wellness Articles</h2><div class="ornament">✦</div></div><div class="blog-grid">{blog_cards()}</div></div></section>
<section class="contact" id="contact"><div class="wrap"><div class="section-head"><span class="eyebrow">GET IN TOUCH</span><h2>Start Your Healing Journey Today</h2><p>Reach out — the CuraNest team can answer questions about services and consultation options.</p><div class="ornament">✦</div></div><div class="contact-grid"><article class="contact-card"><span>☎</span><h3>Call Us</h3><a href="tel:+919036093733">+91 90360 93733</a></article><article class="contact-card"><span>✉</span><h3>Email</h3><a href="mailto:curanestholistic@gmail.com">curanestholistic@gmail.com</a></article><article class="contact-card"><span>◉</span><h3>WhatsApp</h3><a href="{WA}" target="_blank" rel="noopener">Chat with our team now</a></article></div></div></section>
<section class="lead"><div class="lead-box"><div class="section-head"><span class="eyebrow">FREE WELLNESS GUIDANCE</span><h2>Book Your Consultation</h2><div class="ornament">✦</div></div><form class="lead-form" id="lead-form-bottom"><input name="name" placeholder="Full Name" required><input name="phone" placeholder="Phone Number" required><input name="city" placeholder="City" required><input name="email" type="email" placeholder="Email Address"><input name="message" placeholder="Health Concern" required><select name="preference"><option>Online</option><option>In-Clinic (Bangalore)</option><option>Phone Call</option></select><label class="consent"><input type="checkbox" name="consent" required> I agree to be contacted about this enquiry.</label><button class="btn" type="submit">GET FREE WELLNESS GUIDANCE →</button><p id="form-status-bottom" aria-live="polite"></p></form></div></section>
<footer><div class="footer-inner"><a class="brand" href="#home"><img src="{LOGO}" alt=""><span><strong style="color:#fff">CuraNest</strong><small>HOLISTIC HEALTH HUB</small></span></a><p>Heal • Balance • Transform Naturally</p><div class="footer-links"><a href="#home">Home</a><a href="#about">About</a><a href="#services">Services</a><a href="#consultation">Consultation</a><a href="#testimonials">Testimonials</a><a href="#blog">Blog</a><a href="#contact">Contact</a></div><p>© 2026 CURANEST Holistic Health Hub. All rights reserved.</p></div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">◉</a>
</div>
"""

ui.add_head_html(f"<style>{CSS}</style>")
ui.add_head_html("""<style>.mobile-nav{display:none;position:sticky;top:70px;z-index:19;background:#fff;padding:12px 20px;box-shadow:0 8px 15px #0001}.mobile-nav.open{display:grid;gap:13px}.mobile-nav a{color:#214d35;text-decoration:none;font-size:13px;font-weight:600}</style>""")

@app.post("/api/enquiries")
async def create_enquiry(request: Request):
    data = await request.json()
    required = ("name", "phone", "city", "message")
    if not all(str(data.get(k, "")).strip() for k in required):
        return {"ok": False, "message": "Please complete all required fields."}
    if not data.get("consent"):
        return {"ok": False, "message": "Please provide consent before submitting."}
    await sync_to_async(ConsultationEnquiry.objects.create)(
        name=str(data["name"]).strip()[:120],
        phone=str(data["phone"]).strip()[:30],
        city=str(data["city"]).strip()[:100],
        email=str(data.get("email", "")).strip()[:254],
        message=str(data["message"]).strip()[:1000],
        preference=str(data.get("preference", "Online"))[:30],
        consent=True,
    )
    return {"ok": True, "message": "Thank you. Your enquiry has been saved."}

@ui.page("/")
def homepage():
    ui.html(HTML, sanitize=False).classes("w-full")
    ui.run_javascript("""
    document.querySelectorAll('.lead-form').forEach((form) => {
      form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const fd = new FormData(form);
        const payload = Object.fromEntries(fd.entries());
        payload.consent = fd.get('consent') === 'on';
        const status = form.querySelector('[aria-live="polite"]');
        status.textContent = 'Submitting your enquiry…';
        try {
          const response = await fetch('/api/enquiries', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
          const result = await response.json();
          status.textContent = result.message || 'Unable to submit. Please try again.';
          if (result.ok) {
            const message = encodeURIComponent('Hello CuraNest, I submitted a consultation enquiry. Name: '+payload.name+'. Phone: '+payload.phone+'. City: '+payload.city+'. Concern: '+payload.message);
            form.reset();
            window.open('https://wa.me/919036093733?text='+message, '_blank', 'noopener');
          }
        } catch (error) { status.textContent = 'Unable to submit right now. Please try again later.'; }
      });
    });
    """)

ui.run(
    title="CuraNest | Holistic Health Hub",
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8080")),
    reload=False,
    show=False,
    storage_secret=os.getenv("NICEGUI_STORAGE_SECRET", "local-demo-secret-change-before-deployment"),
)
