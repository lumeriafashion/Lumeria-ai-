import reflex as rx
from file_execution.states.product_state import Product
from file_execution.states.cart_state import CartState


def product_card(product: Product) -> rx.Component:
    return rx.el.div(
        rx.el.a(
            rx.el.div(
                rx.el.img(
                    src=product["image"],
                    class_name="w-full h-96 object-cover group-hover:scale-105 transition-transform duration-700",
                ),
                rx.cond(
                    product["price"] < product["original_price"],
                    rx.el.span(
                        "SALE",
                        class_name="absolute top-4 left-4 bg-amber-700 text-white text-[10px] tracking-[0.2em] px-3 py-1",
                    ),
                    rx.fragment(),
                ),
                class_name="relative overflow-hidden bg-stone-100",
            ),
            href=f"/product/{product['id']}",
            class_name="block",
        ),
        rx.el.div(
            rx.el.p(
                product["brand"],
                class_name="text-[10px] tracking-[0.25em] uppercase text-amber-700 font-semibold mb-1",
            ),
            rx.el.a(
                rx.el.h3(
                    product["name"],
                    class_name="font-serif text-lg text-stone-900 mb-2 hover:text-amber-700 transition-colors",
                ),
                href=f"/product/{product['id']}",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        f"${product['price']:.0f}",
                        class_name="text-stone-900 font-medium",
                    ),
                    rx.cond(
                        product["price"] < product["original_price"],
                        rx.el.span(
                            f"${product['original_price']:.0f}",
                            class_name="text-stone-400 line-through text-sm ml-2",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex items-baseline",
                ),
                rx.el.div(
                    rx.icon(
                        "star",
                        class_name="h-3 w-3 text-amber-600 fill-amber-600",
                    ),
                    rx.el.span(
                        f"{product['rating']:.1f}",
                        class_name="text-xs text-stone-600 ml-1",
                    ),
                    class_name="flex items-center",
                ),
                class_name="flex justify-between items-center",
            ),
            rx.el.button(
                "Add to Bag",
                on_click=lambda: CartState.quick_add(product["id"]),
                class_name="w-full mt-4 border border-stone-900 text-stone-900 hover:bg-stone-900 hover:text-amber-100 py-3 text-xs tracking-[0.25em] uppercase font-medium transition-all",
            ),
            class_name="pt-5 pb-2",
        ),
        class_name="group",
    )