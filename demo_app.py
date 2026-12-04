import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from nicegui import ui
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from enquiries.models import ConsultationEnquiry

# CURANEST visual system: forest green, warm ivory and muted gold.
ui.colors(primary="#1d4d2f", secondary="#f7f5ef", accent="#c8a45b")

LOGO = "https://curanestwellness.com/assets/curanest-logo-CLrddbc1.png"
HERO = "https://curanestwellness.com/assets/hero-clinic-t8NcyIZn.jpg"
FOUNDER = "https://curanestwellness.com/assets/founder-oqTRsAtt.jpg"
SERVICES = [
    ("Acupuncture Therapy", "Traditional therapy", "Learn about acupuncture and discuss whether it may be suitable for your needs.", "https://curanestwellness.com/assets/service-acupuncture-D83VNT9b.jpg"),
    ("Hijama / Cupping", "Traditional therapy", "Explore cupping practice, including safety and suitability considerations.", "https://curanestwellness.com/assets/service-hijama-DCMzzGAR.jpg"),
    ("Nutrition Guidance", "Nutrition", "Personalized nutrition and everyday food guidance aligned with your goals.", "https://curanestwellness.com/assets/service-nutrition-CyqTPT2n.jpg"),
    ("Acupressure", "Wellness therapy", "Learn about pressure-point practices and discuss appropriate use.", "https://curanestwellness.com/assets/service-acupressure-CAAD_W1T.jpg"),
    ("Emotional Wellness Support", "Mind & wellbeing", "Supportive conversations and lifestyle practices for stress and wellbeing.", "https://curanestwellness.com/assets/service-emotional-O8begtpU.jpg"),
    ("Moxa Therapy", "Traditional therapy", "Discuss traditional moxibustion and precautions before considering treatment.", "https://curanestwellness.com/assets/service-moxa-CzZ8KBRw.jpg"),
]
NAV = [("Home", "#home"), ("About", "#about"), ("Services", "#services"), ("Consultation", "#consultation"), ("Testimonials", "#testimonials"), ("Blog", "#blog"), ("Contact", "#contact")]

def section_title(eyebrow, title, description=None, light=False):
    with ui.column().classes("w-full items-center text-center gap-2 mb-8"):
        ui.label(eyebrow.upper()).classes("text-xs font-bold tracking-[0.25em] text-amber-700" if not light else "text-xs font-bold tracking-[0.25em] text-amber-300")
        ui.label(title).classes("text-3xl md:text-4xl font-serif font-semibold text-green-950" if not light else "text-3xl md:text-4xl font-serif font-semibold text-white")
        ui.label("✦").classes("text-amber-600 text-2xl")
        if description:
            ui.label(description).classes("max-w-3xl text-center text-sm md:text-base text-gray-600" if not light else "max-w-3xl text-center text-sm md:text-base text-green-100")

def jump_to(target):
    ui.run_javascript(f"document.getElementById('{target}').scrollIntoView({{behavior:'smooth'}})")

@ui.page("/")
def homepage():
    ui.query("body").classes("bg-white")
    with ui.header().classes("w-full bg-[#fbfaf5] text-green-950 shadow-sm px-4 md:px-10 py-2 items-center justify-between"):
        with ui.row().classes("items-center gap-2"):
            ui.image(LOGO).classes("w-12 h-12 object-contain")
            with ui.column().classes("gap-0"):
                ui.label("CuraNest").classes("text-2xl font-serif font-bold text-green-950")
                ui.label("HOLISTIC HEALTH HUB").classes("text-[9px] tracking-[0.25em] text-amber-700")
        with ui.row().classes("hidden md:flex items-center gap-5"):
            for label, target in NAV:
                ui.link(label, target).classes("text-xs font-semibold text-green-950 hover:text-amber-700")
        ui.button("Book Consultation", on_click=lambda: jump_to("consultation")).props("rounded color=primary unelevated").classes("text-xs")

    # Hero with image-led background and consultation card.
    with ui.element("section").props('id=home').classes("w-full relative"):
        with ui.row().classes("w-full items-stretch gap-0"):
            with ui.column().classes("w-full md:w-3/5 min-h-[600px] justify-center px-7 md:px-16 py-16 bg-green-950 text-white gap-4"):
                ui.label("HEAL • BALANCE • TRANSFORM").classes("text-xs font-bold tracking-[0.28em] text-amber-300")
                ui.label("Reverse Lifestyle Diseases").classes("text-4xl md:text-6xl font-serif font-bold leading-tight")
                ui.label("Naturally With Holistic Care").classes("text-3xl md:text-5xl font-serif text-amber-300")
                ui.label("Explore a personalized wellness journey through acupuncture, nutrition, hijama, acupressure and holistic lifestyle guidance at CURANEST Holistic Health Hub.").classes("max-w-2xl text-base text-green-100 leading-8")
                with ui.row().classes("flex-wrap gap-2 mt-2"):
                    for item in ["✓ Personalized Plans", "✓ Natural Therapies", "✓ Holistic Support"]:
                        ui.label(item).classes("rounded-full border border-amber-300/50 px-3 py-2 text-xs")
                with ui.row().classes("flex-wrap gap-3 mt-4"):
                    ui.button("Book Free Consultation", on_click=lambda: jump_to("consultation")).props("color=accent unelevated rounded")
                    ui.button("Chat on WhatsApp", on_click=lambda: ui.run_javascript("window.open('https://wa.me/919036093733','_blank')")).props("outline color=white rounded")
                ui.label("Natural wellness • Individual guidance • Sustainable habits").classes("text-xs text-green-200 mt-2")
            with ui.column().classes("hidden md:flex w-2/5 min-h-[600px] justify-center items-center bg-cover bg-center p-6").style(f"background-image:linear-gradient(#102c2055,#102c2088),url('{HERO}')"):
                ui.image(LOGO).classes("w-40 h-40 object-contain rounded-full bg-white/90 p-4 shadow-xl")
                ui.label("Your wellness journey begins here").classes("text-white text-xl font-serif text-center")

    with ui.element("section").props('id=consultation').classes("w-full bg-[#f7f5ef] py-14 px-4"):
        with ui.column().classes("max-w-5xl mx-auto w-full"):
            with ui.card().classes("w-full rounded-2xl border border-amber-200 shadow-xl p-5 md:p-9"):
                section_title("Free wellness guidance", "Start Your Healing Journey Today", "Share your details and the CuraNest team can follow up about consultation options.")
                with ui.grid(columns=2).classes("w-full gap-4"):
                    name = ui.input("Full Name", placeholder="Your full name").classes("w-full")
                    phone = ui.input("Phone Number", placeholder="Phone number").classes("w-full")
                    city = ui.input("City", placeholder="Your city").classes("w-full")
                    email = ui.input("Email Address", placeholder="Email address").classes("w-full")
                    concern = ui.input("Health Concern", placeholder="What would you like guidance with?").classes("w-full col-span-2")
                    preference = ui.select(["Online (Video Call)", "In-Clinic (Bangalore)", "Phone Call"], value="Online (Video Call)", label="Consultation Preference").classes("w-full col-span-2")
                consent = ui.checkbox("I agree to be contacted about this enquiry.").classes("text-sm")
                status = ui.label().classes("text-sm")

                def submit():
                    if not all([name.value, phone.value, city.value, concern.value]):
                        status.set_text("Please complete your name, phone, city and health concern.")
                        status.classes("text-red-700")
                        return
                    if not consent.value:
                        status.set_text("Please provide consent before submitting.")
                        status.classes("text-red-700")
                        return
                    if email.value:
                        try:
                            validate_email(email.value)
                        except ValidationError:
                            status.set_text("Please enter a valid email address.")
                            status.classes("text-red-700")
                            return
                    try:
                        ConsultationEnquiry.objects.create(
                            name=name.value.strip(), phone=phone.value.strip(), city=city.value.strip(),
                            email=(email.value or "").strip(), message=concern.value.strip(),
                            preference=preference.value, consent=consent.value,
                        )
                        status.set_text("Thank you. Your demo enquiry has been saved.")
                        status.classes("text-green-800")
                        for field in (name, phone, city, email, concern):
                            field.value = ""
                        consent.value = False
                    except Exception:
                        status.set_text("Unable to save this enquiry. Please try again.")
                        status.classes("text-red-700")

                ui.button("Get Free Wellness Guidance  →", on_click=submit).props("color=primary unelevated rounded").classes("w-full mt-3")
                ui.label("Demo only: do not submit real patient or sensitive health information.").classes("text-xs text-gray-500 text-center")

    with ui.element("section").props('id=about').classes("w-full py-16 px-4 bg-white"):
        with ui.row().classes("max-w-6xl mx-auto w-full items-center gap-10"):
            ui.image(FOUNDER).classes("w-full md:w-5/12 h-96 object-cover rounded-xl shadow-xl")
            with ui.column().classes("w-full md:flex-1 gap-3"):
                ui.label("ABOUT CURANEST").classes("text-xs font-bold tracking-[0.25em] text-amber-700")
                ui.label("True healing begins when body, mind & energy are treated together").classes("text-3xl md:text-4xl font-serif font-semibold text-green-950")
                ui.label("At CURANEST, we believe wellbeing is supported when the body, mind, emotions and everyday habits are considered together. Founded by Aafreen Jahan — Acupuncturist & Nutritionist — CURANEST offers holistic therapies, nutrition guidance and lifestyle support.").classes("text-gray-600 leading-8")
                with ui.row().classes("gap-8 mt-4"):
                    for number, caption in [("10+ yrs", "Holistic expertise"), ("12+", "Therapies"), ("Personal", "Guidance")]:
                        with ui.column().classes("gap-0"):
                            ui.label(number).classes("text-2xl font-serif font-bold text-green-900")
                            ui.label(caption).classes("text-xs text-gray-500")

    with ui.element("section").props('id=services').classes("w-full py-16 px-4 bg-[#f7f5ef]"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("What we offer", "Holistic Wellness Services", "Explore CuraNest services. A qualified practitioner can discuss suitability, benefits and limitations.")
            with ui.grid(columns=3).classes("w-full gap-5"):
                for title, category, detail, image in SERVICES:
                    with ui.card().classes("w-full overflow-hidden rounded-xl shadow-md hover:shadow-xl"):
                        ui.image(image).classes("w-full h-48 object-cover")
                        with ui.column().classes("p-4 gap-2"):
                            ui.label(category.upper()).classes("text-[10px] font-bold tracking-widest text-amber-700")
                            ui.label(title).classes("text-xl font-serif font-semibold text-green-950")
                            ui.label(detail).classes("text-sm text-gray-600 min-h-16")
                            ui.link("ENQUIRE ABOUT THIS SERVICE →", "#consultation").classes("text-xs font-bold tracking-wider text-amber-700")

    with ui.element("section").props('id=consultation-details').classes("w-full py-16 px-4 bg-green-950 text-white"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("Personalized session", "1-to-1 Holistic Consultation", "A focused conversation to understand your goals, daily routine and questions, followed by guidance on appropriate next steps.", True)
            with ui.grid(columns=2).classes("w-full gap-8 items-start"):
                with ui.card().classes("bg-[#f7f5ef] text-green-950 rounded-xl p-7"):
                    ui.label("Consultation fee").classes("text-sm font-semibold")
                    ui.label("₹499").classes("text-6xl font-serif font-bold")
                    ui.label("45–60 minute session").classes("text-sm text-gray-600")
                    ui.label("Your wellness journey begins with a thoughtful conversation.").classes("text-lg italic font-serif my-5")
                    ui.button("Book Consultation ↗", on_click=lambda: ui.run_javascript("window.open('https://rzp.io/rzp/l94Elh9S','_blank')")).props("color=accent unelevated rounded").classes("w-full")
                    ui.label("Confirm current fee and availability with the clinic.").classes("text-xs text-gray-500 mt-2")
                with ui.column().classes("gap-5"):
                    for n, title, desc in [
                        ("1", "Understand your goals", "Discuss your concerns, routine, preferences and wellness goals."),
                        ("2", "Review your lifestyle", "Explore nutrition, sleep, activity and stress patterns."),
                        ("3", "Discuss suitable options", "Understand which services may be appropriate and when clinical advice is needed."),
                        ("4", "Plan next steps", "Agree on practical, individualized wellness actions."),
                    ]:
                        with ui.row().classes("items-start gap-4"):
                            ui.label(n).classes("rounded-full border border-amber-300 text-amber-300 w-9 h-9 flex items-center justify-center")
                            with ui.column().classes("gap-1"):
                                ui.label(title).classes("text-lg font-serif text-white")
                                ui.label(desc).classes("text-sm text-green-100")

    with ui.element("section").props('id=why').classes("w-full py-16 px-4 bg-white"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("Why CuraNest", "A Thoughtful, Whole-Person Approach")
            with ui.grid(columns=3).classes("w-full gap-4"):
                for icon, title, desc in [
                    ("🌱", "Personalized Guidance", "Conversations shaped around your needs, goals and preferences."),
                    ("🧭", "Clear Next Steps", "Understand your options and when to consult a medical professional."),
                    ("🤝", "Supportive Care", "A welcoming space to discuss wellness questions and routines."),
                    ("🥗", "Lifestyle Focus", "Practical ideas around nutrition, movement, rest and habits."),
                    ("🌿", "Complementary Options", "Explore traditional wellness services with suitability and safety in mind."),
                    ("💚", "Long-Term Wellbeing", "Build sustainable habits rather than relying on quick fixes."),
                ]:
                    with ui.card().classes("p-5 rounded-xl border border-amber-100 shadow-sm"):
                        ui.label(icon).classes("text-3xl")
                        ui.label(title).classes("text-xl font-serif font-semibold text-green-950")
                        ui.label(desc).classes("text-sm text-gray-600")

    with ui.element("section").props('id=testimonials').classes("w-full py-16 px-4 bg-[#f7f5ef]"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("Client experiences", "Stories Shared With CuraNest", "Replace sample cards with approved, verifiable client reviews before public advertising.")
            with ui.grid(columns=3).classes("w-full gap-5"):
                for title, quote in [
                    ("A supportive experience", "The team took time to understand my routine and gave practical suggestions I could follow."),
                    ("Clear next steps", "I appreciated the time spent explaining options and helping me understand what to discuss with my doctor."),
                    ("Warm and welcoming", "A welcoming environment and a thoughtful conversation about my health goals."),
                ]:
                    with ui.card().classes("p-6 rounded-xl shadow-sm"):
                        ui.label("★★★★★").classes("text-amber-600 tracking-widest")
                        ui.label(title).classes("text-xl font-serif text-green-950")
                        ui.label(f"“{quote}”").classes("text-sm text-gray-600 italic")
                        ui.label("Sample testimonial — replace with approved review").classes("text-xs text-gray-400 mt-3")

    with ui.element("section").props('id=blog').classes("w-full py-16 px-4 bg-white"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("Read & learn", "Health & Wellness Journal", "Educational topics for general wellness conversations.")
            with ui.grid(columns=4).classes("w-full gap-4"):
                for emoji, category, title in [
                    ("🌿", "NUTRITION", "Everyday Nutrition Habits"),
                    ("🪡", "TRADITIONAL THERAPIES", "What to Know About Acupuncture"),
                    ("🧘", "MIND & WELLBEING", "Simple Stress-Management Practices"),
                    ("🌙", "LIFESTYLE", "Building a Consistent Sleep Routine"),
                ]:
                    with ui.card().classes("p-5 rounded-xl shadow-sm"):
                        ui.label(emoji).classes("text-3xl")
                        ui.label(category).classes("text-[10px] tracking-widest text-amber-700 font-bold")
                        ui.label(title).classes("text-lg font-serif text-green-950")
                        ui.link("DISCUSS YOUR GOALS →", "#consultation").classes("text-xs text-amber-700 font-bold")

    with ui.element("section").props('id=faq').classes("w-full py-16 px-4 bg-[#f7f5ef]"):
        with ui.column().classes("max-w-4xl mx-auto w-full"):
            section_title("Your questions", "Frequently Asked Questions")
            for question, answer in [
                ("Is acupuncture painful?", "Experiences vary. Discuss risks, precautions and suitability with a trained practitioner before treatment."),
                ("Can I continue my prescribed medication?", "Never stop, reduce or change prescribed medication based on website content or complementary therapy. Discuss decisions with your prescribing clinician."),
                ("What is hijama / cupping?", "Hijama is a traditional cupping practice. Ask a qualified practitioner about hygiene, risks, contraindications and suitability."),
                ("Do you provide online consultations?", "Use the enquiry form to ask the CuraNest team about current online and in-clinic availability."),
                ("Are these services a replacement for medical care?", "No. Complementary wellness services are not a substitute for diagnosis or treatment from a qualified medical professional."),
            ]:
                with ui.expansion(question).classes("w-full border-b border-amber-200 text-green-950"):
                    ui.label(answer).classes("text-sm text-gray-600 p-2")

    with ui.element("section").props('id=contact').classes("w-full py-16 px-4 bg-green-950 text-white"):
        with ui.column().classes("max-w-6xl mx-auto w-full"):
            section_title("Get in touch", "Start a Conversation With CuraNest", "Contact the team to ask about services, consultation options and availability.", True)
            with ui.grid(columns=4).classes("w-full gap-4"):
                for icon, title, detail, action in [
                    ("☎", "Call us", "+91 90360 93733", "tel:+919036093733"),
                    ("✉", "Email us", "curanestholistic@gmail.com", "mailto:curanestholistic@gmail.com"),
                    ("◉", "WhatsApp", "Chat with the team", "https://wa.me/919036093733"),
                    ("⌖", "Visit us", "In-Clinic • Bangalore", None),
                ]:
                    with ui.card().classes("bg-white/5 border border-amber-300/30 text-center p-5"):
                        ui.label(icon).classes("text-3xl text-amber-300")
                        ui.label(title).classes("text-lg font-semibold text-white")
                        if action:
                            ui.link(detail, action).classes("text-xs text-green-100")
                        else:
                            ui.label(detail).classes("text-xs text-green-100")

    with ui.footer().classes("w-full bg-[#0b2117] text-green-100 px-6 py-8"):
        with ui.row().classes("max-w-6xl mx-auto w-full items-center justify-between flex-wrap gap-4"):
            with ui.row().classes("items-center gap-2"):
                ui.image(LOGO).classes("w-10 h-10 object-contain")
                with ui.column().classes("gap-0"):
                    ui.label("CuraNest").classes("font-serif text-xl text-white")
                    ui.label("HOLISTIC HEALTH HUB").classes("text-[9px] tracking-widest text-amber-300")
            ui.label("Natural wellness • Thoughtful guidance • Sustainable habits").classes("text-xs")
            ui.label("© CuraNest Wellness • General information only, not medical advice").classes("text-xs")

    ui.button("◉", on_click=lambda: ui.run_javascript("window.open('https://wa.me/919036093733','_blank')")).props("round color=positive").classes("fixed bottom-5 right-5 shadow-xl")

ui.run(
    title="CuraNest | Holistic Health Hub",
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8080")),
    reload=False,
    show=False,
    storage_secret=os.getenv("NICEGUI_STORAGE_SECRET", "local-demo-secret-change-before-deployment"),
)
