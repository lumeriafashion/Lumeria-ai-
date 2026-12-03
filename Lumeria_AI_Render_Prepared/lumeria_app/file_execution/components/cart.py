import reflex as rx
from file_execution.states.cart_state import CartState, CartItem


def _cart_row(item: CartItem, index: int) -> rx.Component:
    return rx.el.div(
        rx.el.img(
            src=item["image"], class_name="w-24 h-32 object-cover bg-stone-100"
        ),
        rx.el.div(
            rx.el.p(
                item["brand"],
                class_name="text-[10px] tracking-[0.25em] uppercase text-amber-700 font-semibold",
            ),
            rx.el.p(
                item["name"],
                class_name="font-serif text-base text-stone-900 mb-1",
            ),
            rx.el.p(
                f"Size {item['size']} · {item['color']}",
                class_name="text-xs text-stone-500 mb-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        "−",
                        on_click=lambda: CartState.decrement(index),
                        class_name="w-7 h-7 border border-stone-300 hover:border-stone-900",
                    ),
                    rx.el.span(
                        item["quantity"], class_name="w-8 text-center text-sm"
                    ),
                    rx.el.button(
                        "+",
                        on_click=lambda: CartState.increment(index),
                        class_name="w-7 h-7 border border-stone-300 hover:border-stone-900",
                    ),
                    class_name="flex items-center",
                ),
                rx.el.p(
                    f"${item['price'] * item['quantity']:.2f}",
                    class_name="text-sm font-medium text-stone-900",
                ),
                class_name="flex items-center justify-between",
            ),
            class_name="flex-1 ml-4",
        ),
        rx.el.button(
            rx.icon(
                "x", class_name="h-4 w-4 text-stone-400 hover:text-stone-900"
            ),
            on_click=lambda: CartState.remove(index),
            class_name="p-1",
        ),
        class_name="flex items-start py-5 border-b border-stone-200",
    )


def cart_drawer() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CartState.is_open,
            rx.el.div(
                rx.el.div(
                    on_click=CartState.close_drawer,
                    class_name="fixed inset-0 bg-stone-900/40 z-40",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h2(
                                "Your Bag",
                                class_name="font-serif text-2xl text-stone-900",
                            ),
                            rx.el.button(
                                rx.icon("x", class_name="h-5 w-5"),
                                on_click=CartState.close_drawer,
                                class_name="p-2 hover:text-amber-700",
                            ),
                            class_name="flex items-center justify-between px-8 py-6 border-b border-stone-200",
                        ),
                        rx.cond(
                            CartState.items.length() > 0,
                            rx.el.div(
                                rx.el.div(
                                    rx.foreach(
                                        CartState.items,
                                        lambda it, i: _cart_row(it, i),
                                    ),
                                    class_name="px-8 flex-1 overflow-y-auto",
                                ),
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.span(
                                            "Subtotal",
                                            class_name="text-sm text-stone-600",
                                        ),
                                        rx.el.span(
                                            f"${CartState.subtotal:.2f}",
                                            class_name="text-sm font-medium",
                                        ),
                                        class_name="flex justify-between mb-2",
                                    ),
                                    rx.el.div(
                                        rx.el.span(
                                            "Shipping",
                                            class_name="text-sm text-stone-600",
                                        ),
                                        rx.el.span(
                                            f"${CartState.shipping:.2f}",
                                            class_name="text-sm font-medium",
                                        ),
                                        class_name="flex justify-between mb-4",
                                    ),
                                    rx.el.div(
                                        rx.el.span(
                                            "Total",
                                            class_name="font-serif text-lg",
                                        ),
                                        rx.el.span(
                                            f"${CartState.total:.2f}",
                                            class_name="font-serif text-lg text-amber-700",
                                        ),
                                        class_name="flex justify-between pt-4 border-t border-stone-200 mb-6",
                                    ),
                                    rx.el.a(
                                        rx.el.button(
                                            "Proceed to Checkout",
                                            class_name="w-full bg-stone-900 hover:bg-stone-800 text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium",
                                        ),
                                        href="/checkout",
                                        on_click=CartState.close_drawer,
                                    ),
                                    class_name="px-8 py-6 border-t border-stone-200 bg-[#faf7f2]",
                                ),
                                class_name="flex flex-col h-[calc(100%-88px)]",
                            ),
                            rx.el.div(
                                rx.icon(
                                    "shopping-bag",
                                    class_name="h-12 w-12 text-stone-300 mb-4",
                                ),
                                rx.el.p(
                                    "Your bag is empty",
                                    class_name="font-serif text-xl text-stone-700 mb-2",
                                ),
                                rx.el.p(
                                    "Discover our newest arrivals",
                                    class_name="text-sm text-stone-500 mb-6",
                                ),
                                rx.el.a(
                                    "Continue Shopping",
                                    href="/discover",
                                    on_click=CartState.close_drawer,
                                    class_name="border border-stone-900 hover:bg-stone-900 hover:text-amber-100 px-8 py-3 text-xs tracking-[0.3em] uppercase font-medium",
                                ),
                                class_name="flex flex-col items-center justify-center h-full px-8",
                            ),
                        ),
                        class_name="fixed right-0 top-0 h-full w-full max-w-md bg-white z-50 shadow-2xl",
                    ),
                ),
            ),
            rx.fragment(),
        ),
    )