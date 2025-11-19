import reflex as rx
from app.states.state import State, Testimonial


def testimonial_card(testimonial: Testimonial) -> rx.Component:
    """A card to display a customer testimonial."""
    return rx.el.div(
        rx.el.p(
            f'''"{testimonial["quote"]}"''',
            class_name="text-lg text-gray-700 italic mb-6",
        ),
        rx.el.div(
            rx.image(
                src=f"https://api.dicebear.com/9.x/initials/svg?seed={testimonial['avatar_seed']}",
                class_name="h-12 w-12 rounded-full",
            ),
            rx.el.div(
                rx.el.p(testimonial["name"], class_name="font-semibold text-gray-800"),
                rx.el.p(testimonial["role"], class_name="text-gray-500 text-sm"),
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="""
            p-8 bg-white rounded-2xl border border-gray-100 shadow-sm
            transform transition-transform duration-300 hover:scale-105
        """,
    )


def social_proof_section() -> rx.Component:
    """A section with customer testimonials."""
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Trusted by Teams Worldwide",
                class_name="text-3xl md:text-4xl font-bold text-gray-800 text-center",
            ),
            rx.el.p(
                "Don't just take our word for it. Here's what our customers have to say.",
                class_name="mt-4 text-lg text-gray-600 text-center max-w-2xl mx-auto",
            ),
            rx.el.div(
                rx.foreach(State.testimonials, testimonial_card),
                class_name="mt-16 grid grid-cols-1 lg:grid-cols-3 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-20 md:py-28 bg-gray-50",
        id="testimonials",
    )