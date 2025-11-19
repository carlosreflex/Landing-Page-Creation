import reflex as rx


def navbar() -> rx.Component:
    """A clean navigation header with logo and CTA button."""
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.icon("box", class_name="h-8 w-8 text-orange-500"),
                rx.el.span("SaaSify", class_name="text-2xl font-bold text-gray-800"),
                class_name="flex items-center gap-3",
            ),
            rx.el.div(
                rx.el.a(
                    "Features",
                    href="#features",
                    class_name="hidden md:block text-gray-600 hover:text-orange-500 transition-colors duration-300",
                ),
                rx.el.a(
                    "Testimonials",
                    href="#testimonials",
                    class_name="hidden md:block text-gray-600 hover:text-orange-500 transition-colors duration-300",
                ),
                rx.el.a(
                    "Pricing",
                    href="#",
                    class_name="hidden md:block text-gray-600 hover:text-orange-500 transition-colors duration-300",
                ),
                class_name="flex items-center gap-8 font-medium",
            ),
            rx.el.a(
                rx.el.button(
                    "Get Started Free",
                    rx.icon("arrow-right", class_name="ml-2 h-4 w-4"),
                    class_name="""
                        bg-gradient-to-r from-orange-500 to-red-500 text-white
                        px-5 py-2.5 rounded-xl font-semibold flex items-center
                        hover:from-orange-600 hover:to-red-600
                        transition-all duration-300 transform hover:-translate-y-0.5
                        shadow-md hover:shadow-lg
                    """,
                ),
                href="#",
            ),
            class_name="flex items-center justify-between w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="w-full py-4 sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-100",
    )