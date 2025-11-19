import reflex as rx
from app.states.state import State, Feature


def feature_card(feature: Feature) -> rx.Component:
    """A card to display a single feature."""
    return rx.el.div(
        rx.el.div(
            rx.icon(feature["icon"], class_name="h-8 w-8 text-orange-500"),
            class_name="flex items-center justify-center h-16 w-16 rounded-2xl bg-orange-100 mb-6",
        ),
        rx.el.h3(feature["title"], class_name="text-xl font-bold text-gray-800 mb-2"),
        rx.el.p(feature["description"], class_name="text-gray-600"),
        class_name="""
            p-8 bg-white rounded-2xl border border-gray-100 shadow-sm
            hover:shadow-xl hover:-translate-y-2 transition-all duration-300
        """,
    )


def features_section() -> rx.Component:
    """The features section with 3-4 feature cards."""
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Everything You Need, Nothing You Don't",
                class_name="text-3xl md:text-4xl font-bold text-gray-800 text-center",
            ),
            rx.el.p(
                "Discover the powerful features that make our platform the best choice for your business.",
                class_name="mt-4 text-lg text-gray-600 text-center max-w-2xl mx-auto",
            ),
            rx.el.div(
                rx.foreach(State.features, feature_card),
                class_name="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-20 md:py-28",
        id="features",
    )