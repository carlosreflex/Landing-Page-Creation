import reflex as rx


def cta_section() -> rx.Component:
    """The final call-to-action section."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Ready to Elevate Your Business?",
                    class_name="text-3xl md:text-4xl font-bold text-white text-center",
                ),
                rx.el.p(
                    "Join thousands of satisfied customers and start your journey to success today.",
                    class_name="mt-4 text-lg text-orange-100 text-center max-w-2xl mx-auto",
                ),
                rx.el.a(
                    rx.el.button(
                        "Sign Up Now - It's Free!",
                        class_name="""
                            mt-10 bg-white text-orange-600 px-10 py-4 rounded-xl font-bold text-lg
                            hover:bg-orange-50
                            transition-all duration-300 transform hover:scale-105
                            shadow-2xl
                        """,
                    ),
                    href="#",
                ),
                class_name="flex flex-col items-center",
            ),
            class_name="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-20",
        ),
        class_name="bg-gradient-to-r from-orange-500 to-red-500",
    )