import reflex as rx
from file_execution.states.cart_state import CartState


def _link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="text-sm tracking-widest uppercase text-stone-700 hover:text-amber-700 transition-colors font-medium",
    )


def nav() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            "MVP DEMONSTRATION ONLY · SAMPLE CATALOGUE · NO LIVE PAYMENTS",
            class_name="bg-stone-900 text-amber-100 text-center text-xs tracking-[0.2em] uppercase py-2",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("gem", class_name="h-5 w-5 text-amber-700"),
                        rx.el.span(
                            "LUMERIA",
                            class_name="font-serif text-2xl tracking-[0.35em] text-stone-900",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    href="/",
                ),
                rx.el.nav(
                    _link("Home", "/"),
                    _link("Discover", "/discover"),
                    _link("AI Stylist", "/ai-match"),
                    class_name="hidden md:flex items-center gap-10",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("search", class_name="h-5 w-5 text-stone-700"),
                        class_name="p-2 hover:text-amber-700",
                    ),
                    rx.el.button(
                        rx.icon("heart", class_name="h-5 w-5 text-stone-700"),
                        class_name="p-2 hover:text-amber-700",
                    ),
                    rx.el.button(
                        rx.el.div(
                            rx.icon(
                                "shopping-bag",
                                class_name="h-5 w-5 text-stone-700",
                            ),
                            rx.cond(
                                CartState.item_count > 0,
                                rx.el.span(
                                    CartState.item_count,
                                    class_name="absolute -top-1 -right-1 bg-amber-700 text-white text-[10px] font-semibold rounded-full h-4 w-4 flex items-center justify-center",
                                ),
                                rx.fragment(),
                            ),
                            class_name="relative",
                        ),
                        on_click=CartState.toggle_drawer,
                        class_name="p-2 hover:text-amber-700",
                    ),
                    class_name="flex items-center gap-1",
                ),
                class_name="max-w-7xl mx-auto px-6 py-5 flex items-center justify-between",
            ),
            class_name="bg-[#faf7f2] border-b border-stone-200/70 sticky top-0 z-40 backdrop-blur",
        ),
        class_name="w-full",
    )