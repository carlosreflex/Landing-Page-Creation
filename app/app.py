import reflex as rx
from app.states.state import State
from app.components.navbar import navbar
from app.components.hero import hero
from app.components.features import features_section
from app.components.social_proof import social_proof_section
from app.components.cta_section import cta_section
from app.components.footer import footer


def index() -> rx.Component:
    """The main landing page."""
    return rx.el.main(
        navbar(),
        hero(),
        features_section(),
        social_proof_section(),
        cta_section(),
        footer(),
        class_name="font-['Raleway'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/", title="SaaSify - Supercharge Your Workflow")