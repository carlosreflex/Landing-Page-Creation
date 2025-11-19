import reflex as rx


def hero() -> rx.Component:
    """The hero section with headline, subheadline, CTAs, and a visual element."""
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Supercharge Your Workflow and ",
                    rx.el.span(
                        "Achieve More.",
                        class_name="text-transparent bg-clip-text bg-gradient-to-r from-orange-500 to-red-500",
                    ),
                    class_name="text-4xl md:text-6xl font-extrabold text-gray-800 leading-tight tracking-tighter",
                ),
                rx.el.p(
                    "The ultimate platform to streamline your operations, boost productivity, and drive growth. Get started in minutes.",
                    class_name="mt-6 text-lg text-gray-600 max-w-2xl",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.el.button(
                            "Start Your Free Trial",
                            rx.icon("circle_play", class_name="ml-2 h-5 w-5"),
                            class_name="""
                                bg-gradient-to-r from-orange-500 to-red-500 text-white
                                px-8 py-3 rounded-xl font-semibold flex items-center text-lg
                                hover:from-orange-600 hover:to-red-600
                                transition-all duration-300 transform hover:-translate-y-1
                                shadow-lg hover:shadow-xl
                            """,
                        ),
                        href="#",
                    ),
                    rx.el.a(
                        rx.el.button(
                            "Book a Demo",
                            rx.icon("calendar", class_name="mr-2 h-5 w-5"),
                            class_name="""
                                bg-white text-gray-700 px-8 py-3 rounded-xl font-semibold flex items-center text-lg
                                border border-gray-200
                                hover:bg-gray-50 hover:border-gray-300
                                transition-all duration-300 transform hover:-translate-y-1
                                shadow-md hover:shadow-lg
                            """,
                        ),
                        href="#",
                    ),
                    class_name="mt-10 flex flex-col sm:flex-row items-center gap-6",
                ),
                class_name="flex flex-col items-center md:items-start text-center md:text-left w-full md:w-1/2",
            ),
            rx.el.div(
                rx.image(
                    src="/placeholder.svg",
                    class_name="""
                        w-full h-auto rounded-2xl shadow-2xl transform
                        hover:scale-105 transition-transform duration-500
                        border-4 border-white
                    """,
                ),
                class_name="w-full md:w-1/2 mt-12 md:mt-0 p-4",
            ),
            class_name="flex flex-col md:flex-row items-center justify-between w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-20 md:py-32 bg-gray-50",
    )