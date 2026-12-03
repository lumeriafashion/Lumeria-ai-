import reflex as rx
from file_execution.states.product_state import ProductState
from file_execution.components.product_card import product_card


def _hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "AUTUMN COLLECTION 2025",
                    class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-6",
                ),
                rx.el.h1(
                    "Quiet Luxury,",
                    rx.el.br(),
                    rx.el.span(
                        "Considered Craft.", class_name="italic text-amber-700"
                    ),
                    class_name="font-serif text-5xl md:text-7xl leading-[1.1] text-stone-900 mb-8",
                ),
                rx.el.p(
                    "Artisan-made silhouettes in the finest silks, cashmeres and leathers — designed to be lived in and passed on.",
                    class_name="text-stone-600 text-lg leading-relaxed max-w-lg mb-10",
                ),
                rx.el.div(
                    rx.el.a(
                        "Discover the Collection",
                        href="/discover",
                        class_name="bg-stone-900 hover:bg-stone-800 text-amber-100 px-10 py-4 text-xs tracking-[0.3em] uppercase font-medium",
                    ),
                    rx.el.a(
                        "AI Stylist ",
                        rx.icon("sparkles", class_name="inline h-3 w-3 ml-1"),
                        href="/ai-match",
                        class_name="border border-stone-900 hover:bg-stone-900 hover:text-amber-100 text-stone-900 px-10 py-4 text-xs tracking-[0.3em] uppercase font-medium",
                    ),
                    class_name="flex flex-wrap gap-4",
                ),
                class_name="flex flex-col justify-center py-20 md:py-32",
            ),
            rx.el.div(
                rx.el.img(
                    src="https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=1200&q=80",
                    class_name="w-full h-[600px] md:h-[720px] object-cover",
                ),
                rx.el.div(
                    rx.el.p(
                        "Atelier Milano",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-700 mb-1",
                    ),
                    rx.el.p(
                        "Est. 1974",
                        class_name="font-serif text-lg text-stone-900",
                    ),
                    class_name="absolute bottom-8 left-8 bg-[#faf7f2]/95 backdrop-blur px-6 py-4 border border-stone-200",
                ),
                class_name="relative",
            ),
            class_name="grid md:grid-cols-2 gap-12 max-w-7xl mx-auto px-6",
        ),
        class_name="bg-[#faf7f2]",
    )


def _categories() -> rx.Component:
    tiles = [
        (
            "Ready-to-Wear",
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=800&q=80",
            "Dresses",
        ),
        (
            "Outerwear",
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
            "Outerwear",
        ),
        (
            "Leather Goods",
            "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?auto=format&fit=crop&w=800&q=80",
            "Bags",
        ),
        (
            "Fine Jewelry",
            "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?auto=format&fit=crop&w=800&q=80",
            "Jewelry",
        ),
    ]

    def tile(t: tuple) -> rx.Component:
        return rx.el.a(
            rx.el.div(
                rx.el.img(
                    src=t[1],
                    class_name="w-full h-80 object-cover group-hover:scale-105 transition-transform duration-700",
                ),
                rx.el.div(
                    rx.el.p(t[0], class_name="font-serif text-2xl text-white"),
                    rx.el.p(
                        "Shop now →",
                        class_name="text-xs tracking-[0.3em] uppercase text-amber-200 mt-2",
                    ),
                    class_name="absolute bottom-8 left-8",
                ),
                class_name="relative overflow-hidden bg-stone-900",
            ),
            href="/discover",
            class_name="block group",
        )

    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "EXPLORE",
                    class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-3 text-center",
                ),
                rx.el.h2(
                    "Universes of Lumeria",
                    class_name="font-serif text-4xl md:text-5xl text-stone-900 text-center mb-16",
                ),
            ),
            rx.el.div(
                *[tile(t) for t in tiles],
                class_name="grid grid-cols-2 md:grid-cols-4 gap-6",
            ),
            class_name="max-w-7xl mx-auto px-6 py-24",
        ),
        class_name="bg-white",
    )


def _featured() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "HAND-PICKED",
                        class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-3",
                    ),
                    rx.el.h2(
                        "Signature Selections",
                        class_name="font-serif text-4xl md:text-5xl text-stone-900",
                    ),
                ),
                rx.el.a(
                    "View All →",
                    href="/discover",
                    class_name="text-xs tracking-[0.3em] uppercase text-stone-900 hover:text-amber-700 font-medium",
                ),
                class_name="flex items-end justify-between mb-14",
            ),
            rx.el.div(
                rx.foreach(ProductState.featured, product_card),
                class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-6 py-24",
        ),
        class_name="bg-[#faf7f2]",
    )


def _ai_banner() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon("sparkles", class_name="h-8 w-8 text-amber-600 mb-6"),
                rx.el.p(
                    "AI STYLIST",
                    class_name="text-xs tracking-[0.4em] text-amber-500 font-semibold mb-4",
                ),
                rx.el.h2(
                    "Your personal atelier,",
                    rx.el.br(),
                    rx.el.span(
                        "intelligently curated.",
                        class_name="italic text-amber-500",
                    ),
                    class_name="font-serif text-4xl md:text-5xl text-stone-100 mb-6",
                ),
                rx.el.p(
                    "Tell us the occasion, mood and palette. Our AI stylist composes a look from the entire Lumeria maison.",
                    class_name="text-stone-400 text-lg mb-10 max-w-lg",
                ),
                rx.el.a(
                    "Try the AI Stylist",
                    href="/ai-match",
                    class_name="inline-block bg-amber-600 hover:bg-amber-500 text-stone-900 px-10 py-4 text-xs tracking-[0.3em] uppercase font-semibold",
                ),
                class_name="max-w-2xl",
            ),
            class_name="max-w-7xl mx-auto px-6 py-24",
        ),
        class_name="bg-stone-950",
    )


def home_page() -> rx.Component:
    return rx.el.div(
        _hero(),
        _categories(),
        _featured(),
        _ai_banner(),
    )