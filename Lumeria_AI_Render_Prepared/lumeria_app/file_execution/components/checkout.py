import reflex as rx
from file_execution.states.checkout_state import CheckoutState
from file_execution.states.cart_state import CartState, CartItem


def _step_indicator() -> rx.Component:
    def s(n: int, label: str) -> rx.Component:
        active = CheckoutState.step >= n
        return rx.el.div(
            rx.el.div(
                n,
                class_name=rx.cond(
                    active,
                    "w-8 h-8 rounded-full bg-stone-900 text-amber-100 flex items-center justify-center text-sm font-medium",
                    "w-8 h-8 rounded-full bg-stone-200 text-stone-500 flex items-center justify-center text-sm font-medium",
                ),
            ),
            rx.el.span(
                label,
                class_name=rx.cond(
                    active,
                    "text-xs tracking-[0.25em] uppercase text-stone-900 font-semibold ml-3",
                    "text-xs tracking-[0.25em] uppercase text-stone-400 ml-3",
                ),
            ),
            class_name="flex items-center",
        )

    return rx.el.div(
        s(1, "Shipping"),
        rx.el.div(class_name="flex-1 h-px bg-stone-300 mx-4"),
        s(2, "Payment"),
        rx.el.div(class_name="flex-1 h-px bg-stone-300 mx-4"),
        s(3, "Review"),
        class_name="flex items-center max-w-2xl mx-auto mb-12",
    )


def _input(
    label: str, name: str, placeholder: str = "", type_: str = "text"
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-2",
        ),
        rx.el.input(
            name=name,
            placeholder=placeholder,
            type=type_,
            required=True,
            class_name="w-full px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm bg-white",
        ),
        class_name="mb-5",
    )


def _shipping_form() -> rx.Component:
    return rx.el.form(
        _input("Email", "email", "you@example.com", "email"),
        _input("Full Name", "full_name", "Isabella Rossi"),
        _input("Address", "address", "Via Montenapoleone 12"),
        rx.el.div(
            _input("City", "city", "Milano"),
            _input("Postal Code", "postal_code", "20121"),
            class_name="grid grid-cols-2 gap-4",
        ),
        _input("Country", "country", "Italy"),
        rx.el.button(
            "Continue to Payment",
            type="submit",
            class_name="w-full bg-stone-900 hover:bg-stone-800 text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium mt-4",
        ),
        on_submit=CheckoutState.submit_shipping,
    )


def _payment_form() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("info", class_name="h-6 w-6 text-amber-700 mb-3"),
            rx.el.h3(
                "Demo checkout",
                class_name="font-serif text-2xl text-stone-900 mb-2",
            ),
            rx.el.p(
                "Payment processing is not connected in this MVP. No card details or payment information will be requested or collected.",
                class_name="text-sm leading-6 text-stone-600",
            ),
            class_name="bg-amber-50 border border-amber-200 p-5 mb-6",
        ),
        rx.el.div(
            rx.el.button(
                "Back",
                type="button",
                on_click=CheckoutState.prev_step,
                class_name="border border-stone-900 text-stone-900 hover:bg-stone-900 hover:text-amber-100 px-8 py-4 text-xs tracking-[0.3em] uppercase font-medium",
            ),
            rx.el.button(
                "Continue to Review",
                type="button",
                on_click=CheckoutState.submit_demo_payment,
                class_name="flex-1 bg-stone-900 hover:bg-stone-800 text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium",
            ),
            class_name="flex gap-4 mt-4",
        ),
    )


def _review() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Shipping To",
                    class_name="text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-2",
                ),
                rx.el.p(CheckoutState.full_name, class_name="text-stone-900"),
                rx.el.p(
                    CheckoutState.address, class_name="text-stone-600 text-sm"
                ),
                rx.el.p(
                    f"{CheckoutState.city}, {CheckoutState.postal_code}",
                    class_name="text-stone-600 text-sm",
                ),
                rx.el.p(
                    CheckoutState.country, class_name="text-stone-600 text-sm"
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.h3(
                    "Payment",
                    class_name="text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-2",
                ),
                rx.el.p(
                    "Demo checkout – no payment collected",
                    class_name="text-stone-900",
                ),
                class_name="mb-6",
            ),
            class_name="p-6 bg-stone-50 border border-stone-200",
        ),
        rx.el.div(
            rx.el.button(
                "Back",
                on_click=CheckoutState.prev_step,
                class_name="border border-stone-900 text-stone-900 hover:bg-stone-900 hover:text-amber-100 px-8 py-4 text-xs tracking-[0.3em] uppercase font-medium",
            ),
            rx.el.button(
                "Place Order",
                on_click=CheckoutState.place_order,
                class_name="flex-1 bg-amber-700 hover:bg-amber-600 text-white py-4 text-xs tracking-[0.3em] uppercase font-medium",
            ),
            class_name="flex gap-4 mt-6",
        ),
    )


def _order_summary_row(item: CartItem) -> rx.Component:
    return rx.el.div(
        rx.el.img(src=item["image"], class_name="w-16 h-20 object-cover"),
        rx.el.div(
            rx.el.p(
                item["name"], class_name="font-serif text-sm text-stone-900"
            ),
            rx.el.p(
                f"Size {item['size']} · Qty {item['quantity']}",
                class_name="text-xs text-stone-500",
            ),
            class_name="flex-1 ml-3",
        ),
        rx.el.p(
            f"${item['price'] * item['quantity']:.2f}",
            class_name="text-sm font-medium",
        ),
        class_name="flex items-center py-3 border-b border-stone-200",
    )


def checkout_page() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CheckoutState.order_placed,
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "circle-check",
                        class_name="h-16 w-16 text-amber-600 mx-auto mb-6",
                    ),
                    rx.el.h1(
                        "Thank you",
                        class_name="font-serif text-5xl text-stone-900 text-center mb-4",
                    ),
                    rx.el.p(
                        "Demo order created. No payment was processed.",
                        class_name="text-stone-600 text-center mb-2",
                    ),
                    rx.el.p(
                        f"Order {CheckoutState.order_id}",
                        class_name="text-amber-700 text-center font-medium tracking-wider mb-10",
                    ),
                    rx.el.a(
                        "Continue Shopping",
                        href="/discover",
                        on_click=CheckoutState.reset_checkout,
                        class_name="inline-block border border-stone-900 hover:bg-stone-900 hover:text-amber-100 px-10 py-4 text-xs tracking-[0.3em] uppercase font-medium",
                    ),
                    class_name="max-w-lg mx-auto text-center py-24",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Checkout",
                        class_name="font-serif text-4xl md:text-5xl text-stone-900 text-center mb-3",
                    ),
                    rx.el.p(
                        "DEMO CHECKOUT · NO PAYMENT PROCESSING",
                        class_name="text-xs tracking-[0.3em] uppercase text-amber-700 text-center mb-14",
                    ),
                    _step_indicator(),
                    rx.el.div(
                        rx.el.div(
                            rx.match(
                                CheckoutState.step,
                                (1, _shipping_form()),
                                (2, _payment_form()),
                                (3, _review()),
                                _shipping_form(),
                            ),
                            class_name="bg-white p-8 border border-stone-200",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "Order Summary",
                                class_name="font-serif text-xl text-stone-900 mb-4",
                            ),
                            rx.el.div(
                                rx.foreach(CartState.items, _order_summary_row),
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.span(
                                        "Subtotal",
                                        class_name="text-sm text-stone-600",
                                    ),
                                    rx.el.span(
                                        f"${CartState.subtotal:.2f}",
                                        class_name="text-sm",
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
                                        class_name="text-sm",
                                    ),
                                    class_name="flex justify-between mb-2",
                                ),
                                rx.el.div(
                                    rx.el.span(
                                        "Tax",
                                        class_name="text-sm text-stone-600",
                                    ),
                                    rx.el.span(
                                        f"${CartState.tax:.2f}",
                                        class_name="text-sm",
                                    ),
                                    class_name="flex justify-between mb-4",
                                ),
                                rx.el.div(
                                    rx.el.span(
                                        "Total", class_name="font-serif text-lg"
                                    ),
                                    rx.el.span(
                                        f"${CartState.total:.2f}",
                                        class_name="font-serif text-lg text-amber-700",
                                    ),
                                    class_name="flex justify-between pt-4 border-t border-stone-300",
                                ),
                                class_name="pt-4",
                            ),
                            class_name="bg-[#faf7f2] p-6 border border-stone-200 h-fit sticky top-28",
                        ),
                        class_name="grid lg:grid-cols-[1fr_400px] gap-8",
                    ),
                    class_name="max-w-6xl mx-auto px-6 py-16",
                ),
            ),
        ),
        class_name="bg-white min-h-screen",
    )