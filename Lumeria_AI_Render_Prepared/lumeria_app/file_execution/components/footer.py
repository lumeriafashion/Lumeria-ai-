import reflex as rx


def _col(title: str, items: list[str]) -> rx.Component:
    return rx.el.div(
        rx.el.h4(
            title,
            class_name="text-xs tracking-[0.25em] uppercase text-stone-900 font-semibold mb-4",
        ),
        rx.el.ul(
            *[
                rx.el.li(
                    rx.el.a(
                        i,
                        href="#",
                        class_name="text-sm text-stone-600 hover:text-amber-700 transition-colors",
                    ),
                    class_name="mb-2",
                )
                for i in items
            ],
            class_name="space-y-1",
        ),
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("gem", class_name="h-5 w-5 text-amber-600"),
                        rx.el.span(
                            "LUMERIA",
                            class_name="font-serif text-2xl tracking-[0.35em] text-stone-100",
                        ),
                        class_name="flex items-center gap-2 mb-4",
                    ),
                    rx.el.p(
                        "A house of considered luxury — timeless silhouettes crafted by artisans across Europe.",
                        class_name="text-sm text-stone-400 leading-relaxed max-w-sm",
                    ),
                    rx.el.div(
                        rx.el.input(
                            placeholder="Enter your email",
                            class_name="bg-transparent border border-stone-700 text-stone-200 placeholder-stone-500 px-4 py-3 text-sm w-full rounded-none focus:border-amber-600 outline-none",
                        ),
                        rx.el.button(
                            "Subscribe",
                            class_name="bg-amber-700 hover:bg-amber-600 text-white px-6 py-3 text-xs tracking-[0.2em] uppercase font-medium",
                        ),
                        class_name="flex mt-6 max-w-sm",
                    ),
                    class_name="col-span-2",
                ),
                _col(
                    "Maison",
                    ["Our Story", "Craftsmanship", "Sustainability", "Careers"],
                ),
                _col(
                    "Client Care",
                    ["Contact", "Shipping", "Returns", "Size Guide"],
                ),
                _col(
                    "Follow", ["Instagram", "Pinterest", "TikTok", "Newsletter"]
                ),
                class_name="grid grid-cols-2 md:grid-cols-5 gap-10",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2025 Lumeria Maison · All rights reserved",
                    class_name="text-xs text-stone-500 tracking-wider",
                ),
                rx.el.div(
                    rx.el.a(
                        "Privacy",
                        href="#",
                        class_name="text-xs text-stone-500 hover:text-amber-600",
                    ),
                    rx.el.a(
                        "Terms",
                        href="#",
                        class_name="text-xs text-stone-500 hover:text-amber-600",
                    ),
                    rx.el.a(
                        "Cookies",
                        href="#",
                        class_name="text-xs text-stone-500 hover:text-amber-600",
                    ),
                    class_name="flex gap-6",
                ),
                class_name="flex flex-col md:flex-row justify-between items-center pt-8 mt-16 border-t border-stone-800",
            ),
            class_name="max-w-7xl mx-auto px-6 py-20",
        ),
        class_name="bg-stone-950 text-stone-200",
    )