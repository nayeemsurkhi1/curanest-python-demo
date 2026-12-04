import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from nicegui import ui
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from enquiries.models import ConsultationEnquiry

ui.colors(primary="#28634f", secondary="#e6f0e9", accent="#c58a55")

@ui.page("/")
def homepage():
    with ui.header().classes("items-center justify-between px-6"):
        ui.label("CuraNest Wellness").classes("text-xl font-bold")
        ui.label("Holistic care • Wellness • Support").classes("text-sm")
    with ui.column().classes("w-full items-center gap-8 py-8"):
        with ui.column().classes("w-full max-w-5xl px-4 gap-8"):
            with ui.card().classes("w-full p-8 md:p-12"):
                ui.label("WELLNESS • CARE • CONNECTION").classes("text-xs tracking-widest text-green-800")
                ui.label("Care that supports your wellness journey").classes("text-4xl md:text-5xl font-bold")
                ui.label("Explore wellness services and connect with our team for general information and consultation requests.").classes("text-lg text-gray-600")
                ui.button("Explore consultation form", on_click=lambda: ui.notify("Scroll down to the consultation form")).props("color=primary")
            ui.label("Our services").classes("text-2xl font-bold")
            with ui.grid(columns=2).classes("w-full"):
                for title, detail in [
                    ("Acupuncture", "Learn about available acupuncture services."),
                    ("Hijama", "Ask the clinic about service details and suitability."),
                    ("Nutrition", "General nutrition consultation information."),
                    ("Emotional wellness", "Explore available emotional wellness support."),
                ]:
                    with ui.card().classes("p-5"):
                        ui.label(title).classes("text-lg font-semibold text-green-900")
                        ui.label(detail).classes("text-gray-600")
            with ui.card().classes("w-full p-6"):
                ui.label("Request a consultation").classes("text-2xl font-bold")
                ui.label("Submit a demo enquiry. Please do not enter sensitive medical information.")
                name = ui.input("Full name").classes("w-full")
                phone = ui.input("Phone number").classes("w-full")
                city = ui.input("City").classes("w-full")
                email = ui.input("Email (optional)").classes("w-full")
                message = ui.textarea("How can we help?").classes("w-full")
                preference = ui.select(["Online", "In-person"], value="Online", label="Consultation preference").classes("w-full")
                consent = ui.checkbox("I agree to be contacted about this enquiry.")
                status = ui.label().classes("text-sm")

                def submit():
                    if not all([name.value, phone.value, city.value, message.value]):
                        status.set_text("Please complete name, phone, city and enquiry details.")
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
                            email=(email.value or "").strip(), message=message.value.strip(),
                            preference=preference.value, consent=consent.value,
                        )
                        status.set_text("Thank you. Your demo enquiry has been saved.")
                        status.classes("text-green-700")
                        for field in (name, phone, city, email, message):
                            field.value = ""
                        consent.value = False
                    except Exception:
                        status.set_text("Unable to save the enquiry. Please try again.")
                        status.classes("text-red-700")

                ui.button("Submit enquiry", on_click=submit).props("color=primary")
            ui.label("CuraNest Wellness • General information only, not medical advice.").classes("text-xs text-gray-500")

ui.run(
    title="CuraNest Wellness Python Demo",
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8080")),
    reload=False,
    show=False,
    storage_secret=os.getenv("NICEGUI_STORAGE_SECRET", "local-demo-secret-change-before-deployment"),
)
