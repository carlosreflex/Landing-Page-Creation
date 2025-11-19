import reflex as rx
from typing import TypedDict


class Feature(TypedDict):
    icon: str
    title: str
    description: str


class Testimonial(TypedDict):
    quote: str
    name: str
    role: str
    avatar_seed: str


class State(rx.State):
    """The main state for the landing page."""

    features: list[Feature] = [
        {
            "icon": "zap",
            "title": "Lightning Fast",
            "description": "Experience unparalleled speed and performance. Our infrastructure is optimized for sub-second response times.",
        },
        {
            "icon": "shield-check",
            "title": "Ironclad Security",
            "description": "Your data is protected with enterprise-grade security protocols and end-to-end encryption.",
        },
        {
            "icon": "bar-chart-3",
            "title": "Advanced Analytics",
            "description": "Gain deep insights with our powerful analytics dashboard, turning data into actionable intelligence.",
        },
    ]
    testimonials: list[Testimonial] = [
        {
            "quote": "This platform transformed our workflow. We're now 200% more efficient and can focus on what truly matters.",
            "name": "Sarah Johnson",
            "role": "CEO, Innovate Inc.",
            "avatar_seed": "Sarah",
        },
        {
            "quote": "An indispensable tool for any modern team. The user interface is intuitive and the features are incredibly powerful.",
            "name": "Michael Chen",
            "role": "CTO, Tech Solutions",
            "avatar_seed": "Michael",
        },
        {
            "quote": "The support team is phenomenal. They're always responsive and go above and beyond to help us succeed.",
            "name": "Emily Rodriguez",
            "role": "Product Manager, Creative Co.",
            "avatar_seed": "Emily",
        },
    ]