import reflex as rx


def footer() -> rx.Component:
    """The footer with links and branding."""
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("box", class_name="h-8 w-8 text-orange-500"),
                    rx.el.span(
                        "SaaSify", class_name="text-2xl font-bold text-gray-800"
                    ),
                    class_name="flex items-center gap-3",
                ),
                rx.el.p(
                    "The ultimate platform for modern teams.",
                    class_name="mt-4 text-gray-600 max-w-xs",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3("Product", class_name="font-semibold text-gray-800 mb-4"),
                    rx.el.div(
                        rx.el.a(
                            "Features",
                            href="#features",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Pricing",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Integrations",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "API",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h3("Company", class_name="font-semibold text-gray-800 mb-4"),
                    rx.el.div(
                        rx.el.a(
                            "About",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Careers",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Blog",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Contact",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h3(
                        "Resources", class_name="font-semibold text-gray-800 mb-4"
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Documentation",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Support",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Terms of Service",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        rx.el.a(
                            "Privacy Policy",
                            href="#",
                            class_name="text-gray-600 hover:text-orange-500",
                        ),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                class_name="grid grid-cols-2 md:grid-cols-3 gap-8",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12 w-full max-w-7xl mx-auto",
        ),
        rx.el.div(
            rx.el.p(
                "© 2024 SaaSify, Inc. All rights reserved.",
                class_name="text-sm text-gray-500",
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon(
                        "twitter",
                        class_name="h-5 w-5 text-gray-500 hover:text-orange-500",
                    ),
                    href="#",
                ),
                rx.el.a(
                    rx.icon(
                        "linkedin",
                        class_name="h-5 w-5 text-gray-500 hover:text-orange-500",
                    ),
                    href="#",
                ),
                rx.el.a(
                    rx.icon(
                        "github",
                        class_name="h-5 w-5 text-gray-500 hover:text-orange-500",
                    ),
                    href="#",
                ),
                class_name="flex items-center gap-6",
            ),
            class_name="mt-12 border-t border-gray-100 pt-8 flex items-center justify-between w-full max-w-7xl mx-auto",
        ),
        class_name="px-4 sm:px-6 lg:px-8 py-12 bg-white",
    )