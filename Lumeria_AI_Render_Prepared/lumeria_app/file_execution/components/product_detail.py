import reflex as rx
from file_execution.states.product_state import ProductState
from file_execution.states.cart_state import CartState
from file_execution.components.product_card import product_card


def _color_pill(c: str) -> rx.Component:
    active = CartState.selected_color == c
    return rx.el.button(
        c,
        on_click=lambda: CartState.set_color(c),
        class_name=rx.cond(
            active,
            "px-4 py-2 text-xs tracking-wider bg-stone-900 text-amber-100 border border-stone-900",
            "px-4 py-2 text-xs tracking-wider bg-white text-stone-700 border border-stone-300 hover:border-stone-900",
        ),
    )


def _size_pill(s: str) -> rx.Component:
    active = CartState.selected_size == s
    return rx.el.button(
        s,
        on_click=lambda: CartState.set_size(s),
        class_name=rx.cond(
            active,
            "min-w-14 py-2 text-xs tracking-wider bg-stone-900 text-amber-100 border border-stone-900",
            "min-w-14 py-2 text-xs tracking-wider bg-white text-stone-700 border border-stone-300 hover:border-stone-900",
        ),
    )


def product_detail_page() -> rx.Component:
    p = ProductState.current_product
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.a("Home", href="/", class_name="hover:text-amber-700"),
                rx.el.span(" / ", class_name="mx-2"),
                rx.el.a(
                    "Discover",
                    href="/discover",
                    class_name="hover:text-amber-700",
                ),
                rx.el.span(" / ", class_name="mx-2"),
                rx.el.span(p["name"], class_name="text-stone-900"),
                class_name="text-xs tracking-widest uppercase text-stone-500 mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.img(
                        src=p["image"],
                        class_name="w-full h-[600px] object-cover bg-stone-100",
                    ),
                    class_name="",
                ),
                rx.el.div(
                    rx.el.p(
                        p["brand"],
                        class_name="text-xs tracking-[0.4em] uppercase text-amber-700 font-semibold mb-3",
                    ),
                    rx.el.h1(
                        p["name"],
                        class_name="font-serif text-4xl text-stone-900 mb-4",
                    ),
                    rx.el.div(
                        rx.icon(
                            "star",
                            class_name="h-4 w-4 text-amber-600 fill-amber-600",
                        ),
                        rx.el.span(
                            f"{p['rating']:.1f}",
                            class_name="text-sm text-stone-700 ml-1",
                        ),
                        rx.el.span(
                            "· 128 reviews",
                            class_name="text-sm text-stone-500 ml-2",
                        ),
                        class_name="flex items-center mb-6",
                    ),
                    rx.el.div(
                        rx.el.span(
                            f"${p['price']:.0f}",
                            class_name="font-serif text-3xl text-stone-900",
                        ),
                        rx.cond(
                            p["price"] < p["original_price"],
                            rx.el.span(
                                f"${p['original_price']:.0f}",
                                class_name="text-stone-400 line-through text-lg ml-3",
                            ),
                            rx.fragment(),
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.p(
                        p["description"],
                        class_name="text-stone-600 leading-relaxed mb-8",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Colour",
                            class_name="text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-3",
                        ),
                        rx.el.div(
                            rx.foreach(p["colors"], _color_pill),
                            class_name="flex flex-wrap gap-2",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Size",
                            class_name="text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-3",
                        ),
                        rx.el.div(
                            rx.foreach(p["sizes"], _size_pill),
                            class_name="flex flex-wrap gap-2",
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.button(
                        rx.icon(
                            "shopping-bag", class_name="h-4 w-4 mr-2 inline"
                        ),
                        "Add to Bag",
                        on_click=lambda: CartState.add_from_product(p["id"]),
                        class_name="w-full bg-stone-900 hover:bg-stone-800 text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium mb-3",
                    ),
                    rx.el.button(
                        rx.icon("heart", class_name="h-4 w-4 mr-2 inline"),
                        "Save to Wishlist",
                        class_name="w-full border border-stone-900 text-stone-900 hover:bg-stone-900 hover:text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "truck",
                                class_name="h-5 w-5 text-amber-700 mb-2",
                            ),
                            rx.el.p(
                                "Complimentary Shipping",
                                class_name="text-xs font-semibold text-stone-900",
                            ),
                            rx.el.p(
                                "On orders over $500",
                                class_name="text-xs text-stone-500",
                            ),
                            class_name="text-center",
                        ),
                        rx.el.div(
                            rx.icon(
                                "package",
                                class_name="h-5 w-5 text-amber-700 mb-2",
                            ),
                            rx.el.p(
                                "Signature Packaging",
                                class_name="text-xs font-semibold text-stone-900",
                            ),
                            rx.el.p(
                                "Hand-wrapped in Milano",
                                class_name="text-xs text-stone-500",
                            ),
                            class_name="text-center",
                        ),
                        rx.el.div(
                            rx.icon(
                                "shield-check",
                                class_name="h-5 w-5 text-amber-700 mb-2",
                            ),
                            rx.el.p(
                                "Lifetime Care",
                                class_name="text-xs font-semibold text-stone-900",
                            ),
                            rx.el.p(
                                "Repairs & restoration",
                                class_name="text-xs text-stone-500",
                            ),
                            class_name="text-center",
                        ),
                        class_name="grid grid-cols-3 gap-4 mt-10 pt-8 border-t border-stone-200",
                    ),
                    class_name="pl-0 lg:pl-8",
                ),
                class_name="grid lg:grid-cols-2 gap-10",
            ),
            rx.el.div(
                rx.el.h2(
                    "You May Also Love",
                    class_name="font-serif text-3xl text-stone-900 mb-10 text-center",
                ),
                rx.el.div(
                    rx.foreach(ProductState.related_products, product_card),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8",
                ),
                class_name="mt-24",
            ),
            class_name="max-w-7xl mx-auto px-6 py-12",
        ),
        class_name="bg-[#faf7f2] min-h-screen",
    )